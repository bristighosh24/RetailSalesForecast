import pandas as pd

# Load data
train = pd.read_csv('data/train.csv')
store = pd.read_csv('data/store.csv')

# Merge datasets on 'Store' column
data = pd.merge(train, store, on='Store')

# Convert 'Date' to datetime
data['Date'] = pd.to_datetime(data['Date'])

# Filter open stores (Sales are 0 when closed)
data = data[data['Open'] == 1]

# Handle missing values
data['CompetitionDistance'].fillna(data['CompetitionDistance'].median(), inplace=True)
data.fillna(0, inplace=True)  # Fill other missing values (e.g., Promo2-related)

# Aggregate to monthly sales
data['YearMonth'] = data['Date'].dt.to_period('M').dt.to_timestamp()
monthly_sales = data.groupby(['YearMonth', 'Store']).agg({
    'Sales': 'sum',
    'Promo': 'mean',  # Average promo flag
    'CompetitionDistance': 'first'  # Take first value per store
}).reset_index()

# Prepare for Prophet: Aggregate across all stores
prophet_data = monthly_sales[['YearMonth', 'Sales']].groupby('YearMonth').sum().reset_index()
prophet_data.columns = ['ds', 'y']

# Save processed data
prophet_data.to_csv('data/monthly_sales.csv', index=False)
print("Processed data saved to data/monthly_sales.csv")

# Basic exploration
print("Dataset Preview:")
print(data.head())
print("\nColumns:", data.columns.tolist())
print("\nDate Range:", data['Date'].min(), "to", data['Date'].max())
print("\nMissing Values After Cleaning:\n", data.isnull().sum())