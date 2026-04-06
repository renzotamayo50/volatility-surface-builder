import numpy as np
from scipy.stats import norm


def black_scholes_call_price(spot, strike, time_to_expiry, risk_free_rate, volatility):
    """
    Compute the Black-Scholes price of a European call option.
    """

    if spot <= 0 or strike <= 0 or time_to_expiry <= 0 or volatility <= 0:
        return np.nan

    d1 = (
        np.log(spot / strike)
        + (risk_free_rate + 0.5 * volatility ** 2) * time_to_expiry
    ) / (volatility * np.sqrt(time_to_expiry))

    d2 = d1 - volatility * np.sqrt(time_to_expiry)

    call_price = (
        spot * norm.cdf(d1)
        - strike * np.exp(-risk_free_rate * time_to_expiry) * norm.cdf(d2)
    )

    return call_price