import numpy as np
from scipy.optimize import brentq
from black_scholes import black_scholes_call_price


def implied_volatility_call(
    market_price,
    spot_price,
    strike_price,
    time_to_expiry,
    risk_free_rate,
    tol=1e-6,
    max_iterations=100
):
    """
    Compute implied volatility for a European call option
    using Black-Scholes inversion.
    """

    if market_price is None or np.isnan(market_price) or market_price <= 0:
        return np.nan

    if spot_price <= 0 or strike_price <= 0 or time_to_expiry <= 0:
        return np.nan

    intrinsic_value = max(spot_price - strike_price * np.exp(-risk_free_rate * time_to_expiry), 0)

    if market_price < intrinsic_value:
        return np.nan

    def objective(vol):
        return (
            black_scholes_call_price(
                spot=spot_price,
                strike=strike_price,
                time_to_expiry=time_to_expiry,
                risk_free_rate=risk_free_rate,
                volatility=vol
            ) - market_price
        )

    try:
        return brentq(objective, 1e-6, 5.0, xtol=tol, maxiter=max_iterations)
    except ValueError:
        return np.nan