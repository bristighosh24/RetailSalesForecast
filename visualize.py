import pandas as pd
import plotly.graph_objs as go
import plotly.offline as pyo

# Load data
data = pd.read_csv('data/monthly_sales.csv')
forecast = pd.read_csv('data/forecast.csv')

# Ensure dates are in datetime format
data['ds'] = pd.to_datetime(data['ds'])
forecast['ds'] = pd.to_datetime(forecast['ds'])

# Create traces for the plot
actual = go.Scatter(x=data['ds'], y=data['y'], name='Actual Sales', mode='lines+markers', line=dict(color='blue'))
predicted = go.Scatter(x=forecast['ds'], y=forecast['yhat'], name='Predicted Sales', mode='lines', line=dict(color='red'))
confidence = go.Scatter(
    x=pd.concat([forecast['ds'], forecast['ds'][::-1]]),
    y=pd.concat([forecast['yhat_upper'], forecast['yhat_lower'][::-1]]),
    fill='toself',
    fillcolor='rgba(0,100,80,0.2)',
    line=dict(color='rgba(255,255,255,0)'),
    name='Confidence Interval',
    showlegend=True
)

# Layout and save
layout = go.Layout(
    title='Retail Sales Forecast',
    xaxis=dict(title='Date'),
    yaxis=dict(title='Sales'),
    template='plotly_white'
)
fig = go.Figure(data=[actual, predicted, confidence], layout=layout)
pyo.plot(fig, filename='sales_forecast.html')

print("Plot saved as sales_forecast.html")