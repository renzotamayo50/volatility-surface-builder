import numpy as np
import pandas as pd
import yfinance as yf
from implied_vol import implied_volatility_call

RISK_FREE_RATE = 0.04
MIN_STRIKE_PCT = 0.70
MAX_STRIKE_PCT = 1.30
MAX_EXPIRIES = 8


def get_spot_price(ticker_obj):
    history = ticker_obj.history(period="5d")
    if history.empty:
        raise ValueError("Could not retrieve price history for the underlying.")
    return float(history["Close"].dropna().iloc[-1])


def build_iv_dataset(symbol, risk_free_rate=RISK_FREE_RATE, max_expiries=MAX_EXPIRIES):
    """
    Pull option chains across expiries and compute implied volatilities.
    """
    ticker = yf.Ticker(symbol)
    spot_price = get_spot_price(ticker)

    expiries = list(ticker.options)
    if not expiries:
        raise ValueError(f"No option expiries found for {symbol}.")

    expiries = expiries[:max_expiries]
    today = pd.Timestamp.now().normalize()

    all_frames = []

    print(f"\nUnderlying: {symbol}")
    print(f"Spot price: {spot_price:.2f}")
    print(f"Expiries used: {len(expiries)}\n")

    for expiry in expiries:
        print(f"Processing expiry: {expiry}")

        try:
            chain = ticker.option_chain(expiry)
            calls = chain.calls.copy()
        except Exception as e:
            print(f"Skipping {expiry} due to error: {e}")
            continue

        if calls.empty:
            print("  No call data found.")
            continue

        expiration_date = pd.Timestamp(expiry)
        T = (expiration_date - today).days / 365.0

        if T <= 0:
            print("  Non-positive time to expiry. Skipping.")
            continue

        calls = calls[
            (calls["strike"] >= spot_price * MIN_STRIKE_PCT) &
            (calls["strike"] <= spot_price * MAX_STRIKE_PCT)
        ].copy()

        if calls.empty:
            print("  No strikes left after filtering.")
            continue

        calls["mid_price"] = np.where(
            (calls["bid"] > 0) & (calls["ask"] > 0),
            (calls["bid"] + calls["ask"]) / 2,
            calls["lastPrice"]
        )

        if "volume" not in calls.columns:
            calls["volume"] = 0

        if "openInterest" not in calls.columns:
            calls["openInterest"] = 0

        calls = calls[
            (calls["mid_price"] > 0) &
            ((calls["volume"] > 0) | (calls["openInterest"] > 0))
        ].copy()

        if calls.empty:
            print("  No liquid rows left after filtering.")
            continue

        calls["expiration"] = expiration_date
        calls["time_to_expiry"] = T
        calls["spot_price"] = spot_price

        calls["implied_vol"] = calls.apply(
            lambda row: implied_volatility_call(
                market_price=row["mid_price"],
                S=spot_price,
                K=row["strike"],
                T=T,
                r=risk_free_rate
            ),
            axis=1
        )

        useful_cols = [
            "expiration",
            "time_to_expiry",
            "strike",
            "mid_price",
            "bid",
            "ask",
            "lastPrice",
            "volume",
            "openInterest",
            "implied_vol"
        ]

        all_frames.append(calls[useful_cols])

    if not all_frames:
        raise ValueError("No valid option data was collected.")

    df = pd.concat(all_frames, ignore_index=True)

    df = df.dropna(subset=["implied_vol"]).copy()
    df = df[(df["implied_vol"] >= 0.01) & (df["implied_vol"] <= 3.00)].copy()
    df = df.sort_values(["time_to_expiry", "strike"]).reset_index(drop=True)

    return df