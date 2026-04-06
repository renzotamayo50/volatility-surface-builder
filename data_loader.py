from datetime import datetime

import numpy as np
import pandas as pd
import yfinance as yf

from implied_vol import implied_volatility_call


def build_iv_dataset(symbol, risk_free_rate=0.04, max_expiries=8):
    """
    Download options data from Yahoo Finance, compute implied volatility
    for call options, and return a clean DataFrame.
    """

    ticker = yf.Ticker(symbol)
    spot_price = ticker.history(period="1d")["Close"].iloc[-1]

    expirations = ticker.options[:max_expiries]

    rows = []
    today = pd.Timestamp.today(tz=None).normalize()

    for expiry in expirations:
        print(f"Processing expiry: {expiry}")

        try:
            option_chain = ticker.option_chain(expiry)
            calls = option_chain.calls.copy()

            if calls.empty:
                continue

            expiry_date = pd.to_datetime(expiry)
            time_to_expiry = max((expiry_date - today).days / 365.0, 1 / 365)

            calls["mid_price"] = (calls["bid"] + calls["ask"]) / 2

            calls = calls.replace([np.inf, -np.inf], np.nan)
            calls = calls.dropna(subset=["strike", "bid", "ask", "mid_price"])

            calls = calls[calls["mid_price"] > 0]
            calls = calls[calls["strike"] > 0]

            if calls.empty:
                continue

            calls["time_to_expiry"] = time_to_expiry
            calls["expiration"] = expiry_date.date()

            calls["implied_vol"] = calls.apply(
                lambda row: implied_volatility_call(
                    market_price=row["mid_price"],
                    spot_price=spot_price,
                    strike_price=row["strike"],
                    time_to_expiry=time_to_expiry,
                    risk_free_rate=risk_free_rate
                ),
                axis=1
            )

            calls = calls.dropna(subset=["implied_vol"])
            calls = calls[calls["implied_vol"] > 0]
            calls = calls[calls["implied_vol"] < 5]

            if calls.empty:
                continue

            rows.append(
                calls[
                    [
                        "expiration",
                        "time_to_expiry",
                        "strike",
                        "mid_price",
                        "bid",
                        "ask",
                        "lastPrice",
                        "volume",
                        "openInterest",
                        "implied_vol",
                    ]
                ]
            )

        except Exception as e:
            print(f"Skipping expiry {expiry} due to error: {e}")

    if not rows:
        raise ValueError("No valid implied volatility data was generated.")

    df = pd.concat(rows, ignore_index=True)

    df = df.sort_values(by=["time_to_expiry", "strike"]).reset_index(drop=True)

    return df