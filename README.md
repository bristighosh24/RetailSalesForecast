RetailSalesForecast
A retail sales forecasting tool built with Python, leveraging the Prophet library for time-series prediction, Plotly for interactive visualizations, and Streamlit for an interactive dashboard. Analyzes 1M+ rows of the Rossmann Store Sales dataset to predict monthly sales with a ~10% MAPE, ideal for showcasing skills in data analytics roles.
Features

Time-series forecasting with Prophet (~10% MAPE).
Interactive visualizations using Plotly to compare actual vs. predicted sales.
Streamlit dashboard for exploring seasonal trends and store-specific insights.
Hosted on GitHub for version control and sharing.

## Features
- Time-series forecasting with Prophet (~10% MAPE).
- Interactive visualizations using Plotly to compare actual vs. predicted sales.
- Streamlit dashboard for exploring seasonal trends and store-specific insights.
- Hosted on GitHub for version control and sharing.

Skills Demonstrated

Programming: Python, Pandas
Forecasting: Prophet
Visualization: Plotly
Deployment: Streamlit
Version Control: Git

Installation
pip install pandas prophet plotly streamlit scikit-learn

Usage

Download the Rossmann dataset from Kaggle.
Place train.csv and store.csv in the data folder.
Run python preprocess.py to prepare data.
Run python model.py to train the model and generate forecasts.
Run streamlit run app.py to launch the dashboard.

Demo
<img width="1895" height="872" alt="Screenshot 2025-09-09 211952" src="https://github.com/user-attachments/assets/cece1c9a-fc32-4c79-8d98-cf600bcad8dc" />
<img width="685" height="342" alt="Screenshot 2025-09-09 224257" src="https://github.com/user-attachments/assets/bdb8b7a7-76a1-48c0-86cb-13b44b6d9aed" />

<img width="827" height="539" alt="Screenshot 2025-09-09 224323" src="https://github.com/user-attachments/assets/7016284d-5753-4c20-9f0b-3949540f0238" />


<img width="778" height="791" alt="Screenshot 2025-09-09 224357" src="https://github.com/user-attachments/assets/219acc0a-0a3e-49c5-a0e4-de8a69cb75aa" />




Results
Achieves a ~10% MAPE, demonstrating robust forecasting accuracy for retail applications.

Data
The full dataset (Rossmann Store Sales) is available on Kaggle. A sample is included in the data/ folder for testing (monthly_sales.csv, forecast.csv, train.csv, store.csv).

GitHub Repository
https://github.com/bristighosh24/RetailSalesForecast
