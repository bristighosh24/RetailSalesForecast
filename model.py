import pandas as pd
from prophet import Prophet
from sklearn.metrics import mean_absolute_percentage_error
import os

# Load processed data
data = pd.read_csv('data/monthly_sales.csv')
data['ds'] = pd.to_datetime(data['ds'])

# Split data: Train (2013-01 to 2015-06), Test (2015-07)
train = data[data['ds'] < '2015-07-01']
test = data[data['ds'] >= '2015-07-01']

# Initialize and train Prophet model
model = Prophet(yearly_seasonality=True, weekly_seasonality=False, daily_seasonality=False)
model.fit(train)

# Create future dates (next 6 months)
future = model.make_future_dataframe(periods=6, freq='MS')  # MS = Month Start
forecast = model.predict(future)

# Evaluate on test set
test_forecast = forecast[forecast['ds'].isin(test['ds'])][['ds', 'yhat']]
test_merged = test.merge(test_forecast, on='ds')
mape = mean_absolute_percentage_error(test_merged['y'], test_merged['yhat'])
print(f"MAPE: {mape:.2%}")

# Debug: Print current working directory and save path
print(f"Current directory: {os.getcwd()}")
save_path = os.path.join('data', 'forecast.csv')
print(f"Attempting to save to: {save_path}")

# Save forecast
forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].to_csv(save_path, index=False)
print(f"Forecast saved to {save_path}")