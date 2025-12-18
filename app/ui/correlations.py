import plotly.express as px

def crime_poverty_scatter(df, crime_col, title):
    fig = px.scatter(
        df,
        x="taux_pauvrete",
        y=crime_col,
        hover_name="Code_departement",
        labels={
            "taux_pauvrete": "Taux de pauvreté (%)",
            crime_col: "Taux de criminalité (pour 1 000)",
        },
        trendline="ols", 
    )

    fig.update_layout(
        title=title,
        height=350,
        margin=dict(l=0, r=0, t=40, b=0),
    )

    return fig
