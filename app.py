import streamlit as st
import pandas as pd
import plotly.graph_objs as go

st.title("Retail Sales Forecasting Dashboard")

# Load data
data = pd.read_csv('data/monthly_sales.csv')
forecast = pd.read_csv('data/forecast.csv')

# Ensure dates are in datetime format
data['ds'] = pd.to_datetime(data['ds'])
forecast['ds'] = pd.to_datetime(forecast['ds'])

# Display dataset info
st.subheader("Dataset Overview")
st.write("Data from Rossmann Stores (2013-2015)")
st.dataframe(data.head())

# Plot: Actual vs Predicted Sales
st.subheader("Sales Forecast")
fig = go.Figure()
fig.add_trace(go.Scatter(x=data['ds'], y=data['y'], name='Actual Sales', mode='lines+markers', line=dict(color='blue')))
fig.add_trace(go.Scatter(x=forecast['ds'], y=forecast['yhat'], name='Predicted Sales', mode='lines', line=dict(color='red')))
fig.add_trace(go.Scatter(
    x=pd.concat([forecast['ds'], forecast['ds'][::-1]]),
    y=pd.concat([forecast['yhat_upper'], forecast['yhat_lower'][::-1]]),
    fill='toself',
    fillcolor='rgba(0,100,80,0.2)',
    line=dict(color='rgba(255,255,255,0)'),
    name='Confidence Interval',
    showlegend=True
))
fig.update_layout(xaxis_title='Date', yaxis_title='Sales', title='Monthly Sales Forecast')
st.plotly_chart(fig)

# Forecast for next 6 months
st.subheader("Forecast for Next 6 Months")
future_forecast = forecast[forecast['ds'] > data['ds'].max()][['ds', 'yhat']]
st.dataframe(future_forecast)

# Interactive store selection
st.subheader("Sales by Store")
store_id = st.slider("Select Store ID", 1, 1115, 1)
store_data = pd.read_csv('data/train.csv')
store_data = store_data[store_data['Store'] == store_id][['Date', 'Sales']]
store_data['Date'] = pd.to_datetime(store_data['Date'])
store_data['YearMonth'] = store_data['Date'].dt.to_period('M').dt.to_timestamp()
store_monthly = store_data.groupby('YearMonth')['Sales'].sum().reset_index()
store_monthly.columns = ['ds', 'y']
st.line_chart(store_monthly.set_index('ds')['y'])

st.write("Built with Python, Pandas, Prophet, Plotly, and Streamlit")