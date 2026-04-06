import plotly.graph_objects as go

def plot_iv_surface(df, symbol):
    fig = go.Figure(data=[
        go.Mesh3d(
            x=df["strike"],
            y=df["time_to_expiry"],
            z=df["implied_vol"],
            intensity=df["implied_vol"],
            colorscale="Viridis",
            opacity=0.9
        )
    ])

    fig.update_layout(
        title=f"{symbol} Implied Volatility Surface",
        scene=dict(
            xaxis_title="Strike Price",
            yaxis_title="Time to Expiry (Years)",
            zaxis_title="Implied Volatility"
        )
    )

    return fig