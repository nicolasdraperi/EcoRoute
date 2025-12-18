import plotly.express as px
import json

def crime_map(df, geojson, value_col, title):
    fig = px.choropleth(
        df,
        locations="Code_departement",
        geojson=geojson,
        color=value_col,
        featureidkey="properties.code",
        color_continuous_scale="Reds",
        labels={value_col: "Taux pour 1 000"},
    )

    fig.update_geos(fitbounds="locations", visible=False)
    fig.update_layout(
        title=title,
        height=450,
        margin=dict(l=0, r=0, t=40, b=0),
    )

    return fig
