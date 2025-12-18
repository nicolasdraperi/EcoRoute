import plotly.graph_objects as go

def evolution_chart(df, x, y, title, y_label):
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df[x],
            y=df[y],
            mode="lines+markers"
        )
    )

    fig.update_layout(
        title=title,
        height=250,
        yaxis_title=y_label,
        margin=dict(l=0, r=0, t=40, b=0),
    )

    return fig
