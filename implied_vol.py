import numpy as np
from scipy.optimize import brentq
from black_scholes import black_scholes_call_price


def implied_volatility_call(market_price, S, K, T, r):
    """
    Compute implied volatility by inverting the Black-Scholes call price.
    """
    if market_price <= 0 or S <= 0 or K <= 0 or T <= 0:
        return np.nan

    intrinsic_value = max(S - K * np.exp(-r * T), 0)

    if market_price < intrinsic_value or market_price > S:
        return np.nan

    def objective_function(sigma):
        return black_scholes_call_price(S, K, T, r, sigma) - market_price

    try:
        return brentq(objective_function, 1e-6, 5.0, maxiter=500)
    except ValueError:
        return np.nan