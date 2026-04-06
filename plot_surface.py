import plotly.graph_objects as go


def plot_iv_surface(df, symbol):
    """
    Plot the implied volatility surface using Plotly.
    """
    surface_data = df.pivot_table(
        index="strike",
        columns="time_to_expiry",
        values="implied_vol",
        aggfunc="mean"
    )

    surface_data = surface_data.sort_index().sort_index(axis=1)

    x = surface_data.columns.to_numpy()
    y = surface_data.index.to_numpy()
    z = surface_data.to_numpy()

    fig = go.Figure(
        data=[
            go.Surface(
                x=x,
                y=y,
                z=z
            )
        ]
    )

    fig.update_layout(
        title=f"{symbol} Implied Volatility Surface",
        scene=dict(
            xaxis_title="Time to Expiry (Years)",
            yaxis_title="Strike Price",
            zaxis_title="Implied Volatility"
        ),
        margin=dict(l=10, r=10, b=10, t=50)
    )

    return fig