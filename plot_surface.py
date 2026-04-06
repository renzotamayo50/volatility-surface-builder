import plotly.graph_objects as go


def plot_iv_surface(df, symbol):
    pivot_df = df.pivot_table(
        index="time_to_expiry",
        columns="strike",
        values="implied_vol"
    )

    fig = go.Figure(
        data=[
            go.Surface(
                z=pivot_df.values,
                x=pivot_df.columns,
                y=pivot_df.index
            )
        ]
    )

    fig.update_layout(
        title=f"{symbol} Implied Volatility Surface",
        scene=dict(
            xaxis_title="Strike Price",
            yaxis_title="Time to Expiry (Years)",
            zaxis_title="Implied Volatility"
        ),
        margin=dict(l=0, r=0, b=0, t=50)
    )

    return fig