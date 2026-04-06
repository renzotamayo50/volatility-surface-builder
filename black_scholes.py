import numpy as np
from scipy.stats import norm


def black_scholes_call_price(S, K, T, r, sigma):
    """
    Price a European call option using the Black-Scholes formula.
    """
    if sigma <= 0 or T <= 0 or S <= 0 or K <= 0:
        return np.nan

    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)