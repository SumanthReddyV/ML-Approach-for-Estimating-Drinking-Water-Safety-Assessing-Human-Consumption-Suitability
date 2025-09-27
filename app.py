
import pickle

with open('SVCwq.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

with open('scaler.sav', 'rb') as model2_file:
    model2 = pickle.load(model2_file)

import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import pickle
import numpy as np
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

external_stylesheets = ['https://maxcdn.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css']

app = dash.Dash(__name__, external_stylesheets=external_stylesheets)


app.layout = html.Div([
    html.H1("Machine Learning Approaches for Estimating Drinking Water Safety: Assessing Human Consumption Suitability", className='text-center'),
    html.H2("Drinking Water Safety Prediction App", className='text-center'),

    dcc.Input(id='pH', type='number', placeholder='Measure of acidity or Alkalinity of Water ', className='form-control', style={'width': '250px', 'align':'center'}),
    dcc.Input(id='Hardness', type='number', placeholder='Water Hardness', className='form-control', style={'width': '250px', 'align':'center'}),
    dcc.Input(id='Solids', type='number', placeholder='Total Dissolved Solids (TDS) ', className='form-control', style={'width': '250px', 'align':'center'}),
    dcc.Input(id='Chloramines', type='number', placeholder='Chloramines ', className='form-control', style={'width': '250px', 'align':'center'}),
    dcc.Input(id='Sulfate', type='number', placeholder='Sulfate', className='form-control', style={'width': '250px', 'align':'center'}),
    dcc.Input(id='Conductivity', type='number', placeholder='Conductivity ', className='form-control', style={'width': '250px', 'align':'center'}),
    dcc.Input(id='Organic_carbon', type='number', placeholder='Organic carbon ', className='form-control', style={'width': '250px', 'align':'center'}),
    dcc.Input(id='Trihalomethanes', type='number', placeholder='Trihalomethanes ', className='form-control', style={'width': '250px', 'align':'center'}),
    dcc.Input(id='Turbidity', type='number', placeholder='Measures the Cloudiness or Haziness ', className='form-control', style={'width': '300px', 'align':'center'}),
    
    html.Button('Predict', id='predict-button', className='btn btn-primary mt-3'),
    html.Div(id='output-prediction', style={'margin-top': '20px', 'font-size': '24px', 'text-align': 'center'})
    ,
    html.Div(style={'background-image': 'url("bgimage.jpg")',  # Replace 'your_image_url_here' with your image URL
                    'background-size': 'cover',
                    'background-repeat': 'no-repeat',
                    'top': 0,
                    'left': 0,
                    'right': 0,
                    'bottom': 0,
                    'opacity': 0.5,
                    'z-index': -1,
                    })
], className='d-flex flex-column justify-content-center align-items-center', style={'height': '100vh'})


@app.callback(
    Output('output-prediction', 'children'),
    [Input('predict-button', 'n_clicks')],
    [
        Input('pH', 'value'),
        Input('Hardness', 'value'),
        Input('Solids', 'value'),
        Input('Chloramines', 'value'),
        Input('Sulfate', 'value'),
        Input('Conductivity', 'value'),
        Input('Organic_carbon', 'value'),
        Input('Trihalomethanes', 'value'),
        Input('Turbidity', 'value'),
    ]
)
def update_prediction(n_clicks, pH, Hardness, Solids, Chloramines, Sulfate, Conductivity, Organic_carbon,
                      Trihalomethanes, Turbidity):
    if n_clicks is None:
        return ""
    
    if None in [pH, Hardness, Solids, Chloramines, Sulfate, Conductivity, Organic_carbon,
                      Trihalomethanes, Turbidity]:
        return "Please fill in all the fields."


# def predict_delivery(n_clicks, age, ratings, distance, hour, minute, prep_time):
#     if n_clicks is None:
#         return ''

    # try:
    input_data = np.array([pH, Hardness, Solids, Chloramines, Sulfate, Conductivity, Organic_carbon,
                    Trihalomethanes, Turbidity])
    
    data = model2.transform([input_data])
    prediction = model.predict(data)

    if prediction == 0:
        result = "Not Suitable"
    else:
        result = "Suitable"
    
    return f"Water '{prediction} {result}' for Drinking."
    # except Exception as e:
    #     return f"Error: {str(e)}"


if __name__ == '__main__':
    app.run_server(debug=True)
