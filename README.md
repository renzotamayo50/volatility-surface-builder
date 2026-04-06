# Volatility Surface Builder

A modular Python project that builds an implied volatility surface from live equity options data.

The script pulls option chain data from Yahoo Finance using `yfinance`, computes implied volatility for each strike and expiration by numerically inverting the Black-Scholes model, and visualizes the result as an interactive 3D surface using Plotly.

## Features

- Pulls live option chain data across multiple expirations
- Uses bid and ask quotes to estimate contract mid-prices
- Computes implied volatility with Black-Scholes inversion
- Filters invalid and low-quality option observations
- Exports processed data to CSV
- Generates an interactive 3D implied volatility surface

## Tech Stack

- Python
- yfinance
- pandas
- numpy
- scipy
- plotly

## Project Structure

```text
volatility-surface-builder/
│
├── black_scholes.py
├── data_loader.py
├── implied_vol.py
├── main.py
├── plot_surface.py
├── requirements.txt
├── README.md
├── .gitignore
└── images/
    ├── aapl_iv_surface.html
    ├── aapl_iv_surface_data.csv
    └── iv_surface.png