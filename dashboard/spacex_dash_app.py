import dash
from dash import dcc, html
from dash.dependencies import Input, Output

import pandas as pd
import plotly.express as px

spacex_df = pd.read_csv("dataset_part_2.csv")

app = dash.Dash(__name__)

app.layout = html.Div([

    html.H1("SpaceX Launch Dashboard"),

    dcc.Dropdown(
        id='site-dropdown',
        options=[
            {'label':'All Sites','value':'ALL'}
        ],
        value='ALL'
    ),

    dcc.RangeSlider(
        id='payload-slider',
        min=0,
        max=10000,
        step=1000,
        value=[0,10000]
    ),

    dcc.Graph(id='success-pie-chart'),

    dcc.Graph(id='success-payload-scatter-chart')

])

@app.callback(
    Output('success-pie-chart','figure'),
    Input('site-dropdown','value')
)
def update_pie(site):
    fig = px.pie(
        spacex_df,
        names='Orbit'
    )
    return fig

@app.callback(
    Output('success-payload-scatter-chart','figure'),
    Input('payload-slider','value')
)
def update_scatter(payload):
    fig = px.scatter(
        spacex_df,
        x='PayloadMass',
        y='Class'
    )
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)
