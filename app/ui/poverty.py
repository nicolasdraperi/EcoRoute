import plotly.express as px

def poverty_bar(df, title):
    df_sorted = df.sort_values("taux_pauvrete", ascending=False)

    fig = px.bar(
        df_sorted,
        x="Code_departement",
        y="taux_pauvrete",
        labels={
            "taux_pauvrete": "Taux de pauvreté (%)",
            "Code_departement": "Département",
        },
        text="taux_pauvrete",
    )

    fig.update_xaxes(type="category") 

    fig.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside"
    )

    fig.update_layout(
        title=title,
        height=400,
        xaxis_tickangle=-45,      
        margin=dict(l=0, r=0, t=40, b=120),
    )

    return fig
