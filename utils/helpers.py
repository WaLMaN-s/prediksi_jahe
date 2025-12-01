import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import re

def normalize_data(data, method='minmax'):
    """
    Normalize data using various methods
    """
    if method == 'minmax':
        from sklearn.preprocessing import MinMaxScaler
        scaler = MinMaxScaler()
        return scaler.fit_transform(data.reshape(-1, 1)).flatten(), scaler
    elif method == 'standard':
        from sklearn.preprocessing import StandardScaler
        scaler = StandardScaler()
        return scaler.fit_transform(data.reshape(-1, 1)).flatten(), scaler
    else:
        raise ValueError("Method must be 'minmax' or 'standard'")

def denormalize_data(data, scaler):
    """
    Denormalize data using the provided scaler
    """
    return scaler.inverse_transform(data.reshape(-1, 1)).flatten()

def calculate_moving_average(data, window=7):
    """
    Calculate moving average for the given data
    """
    return pd.Series(data).rolling(window=window).mean().values

def calculate_correlation(x, y):
    """
    Calculate correlation between two arrays
    """
    return np.corrcoef(x, y)[0, 1]

def format_currency(amount):
    """
    Format amount as Indonesian Rupiah
    """
    return f"Rp {amount:,.0f}".replace(",", ".")

def validate_date(date_string):
    """
    Validate if a string is a valid date
    """
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def generate_date_range(start_date, end_date):
    """
    Generate a range of dates between start and end date
    """
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    date_range = pd.date_range(start=start, end=end)
    return [date.strftime('%Y-%m-%d') for date in date_range]

def calculate_percentage_change(old_value, new_value):
    """
    Calculate percentage change between old and new values
    """
    if old_value == 0:
        return 0 if new_value == 0 else float('inf')
    return ((new_value - old_value) / old_value) * 100

def create_lagged_features(data, lags=[1, 2, 3, 7, 14, 30]):
    """
    Create lagged features from time series data
    """
    df = pd.DataFrame({'value': data})
    
    for lag in lags:
        df[f'lag_{lag}'] = df['value'].shift(lag)
    
    return df.dropna()

def calculate_technical_indicators(data, window_short=5, window_long=20):
    """
    Calculate basic technical indicators
    """
    df = pd.DataFrame({'price': data})
    
    # Moving averages
    df['ma_short'] = df['price'].rolling(window=window_short).mean()
    df['ma_long'] = df['price'].rolling(window=window_long).mean()
    
    # Volatility (rolling standard deviation)
    df['volatility'] = df['price'].rolling(window=window_short).std()
    
    # Price rate of change
    df['roc'] = df['price'].pct_change(periods=window_short)
    
    return df.dropna()

def safe_divide(numerator, denominator):
    """
    Safely divide two numbers, returning 0 if denominator is 0
    """
    if denominator == 0:
        return 0
    return numerator / denominator

def round_if_not_none(value, decimals=2):
    """
    Round value to specified decimals if not None
    """
    if value is None:
        return None
    return round(value, decimals)

def convert_to_numeric(value):
    """
    Convert value to numeric, handling common non-numeric values
    """
    if isinstance(value, (int, float)):
        return value
    
    if isinstance(value, str):
        # Remove common currency symbols and separators
        cleaned = re.sub(r'[Rp,\s$€¥£%]', '', value)
        try:
            return float(cleaned)
        except ValueError:
            return 0  # Return 0 for invalid values
    
    return 0

def get_season_from_month(month):
    """
    Get season based on month (for Indonesian climate)
    This is a simplified model - in reality, seasons can vary by region
    """
    if month in [12, 1, 2]:  # December, January, February
        return 'penghujan'  # rainy season
    elif month in [3, 4, 5]:  # March, April, May
        return 'peralihan_1'  # transition season 1
    elif month in [6, 7, 8]:  # June, July, August
        return 'kemarau'  # dry season
    elif month in [9, 10, 11]:  # September, October, November
        return 'peralihan_2'  # transition season 2
    else:
        return 'unknown'

def calculate_agricultural_metrics(price_data, weather_data):
    """
    Calculate agricultural-specific metrics
    """
    metrics = {}
    
    # Price volatility
    metrics['price_volatility'] = np.std(price_data) / np.mean(price_data) if np.mean(price_data) != 0 else 0
    
    # Average weather conditions
    if len(weather_data) > 0:
        metrics['avg_temperature'] = np.mean([w.get('suhu', 0) for w in weather_data])
        metrics['avg_humidity'] = np.mean([w.get('kelembaban', 0) for w in weather_data])
        metrics['avg_rainfall'] = np.mean([w.get('curah_hujan', 0) for w in weather_data])
    
    # Price trend
    if len(price_data) >= 2:
        metrics['price_trend'] = calculate_percentage_change(price_data[0], price_data[-1])
    else:
        metrics['price_trend'] = 0
    
    return metrics

# Example usage
def example_usage():
    """
    Example of how to use helper functions
    """
    # Generate sample data
    sample_data = np.random.rand(100) * 100
    
    # Normalize data
    normalized, scaler = normalize_data(sample_data)
    print(f"Original range: {sample_data.min():.2f} - {sample_data.max():.2f}")
    print(f"Normalized range: {normalized.min():.2f} - {normalized.max():.2f}")
    
    # Moving average
    ma = calculate_moving_average(sample_data, window=7)
    print(f"Moving average shape: {len(ma)}")
    
    # Currency formatting
    print(f"Formatted currency: {format_currency(12500000)}")
    
    # Percentage change
    change = calculate_percentage_change(100, 120)
    print(f"Percentage change: {change:.2f}%")
    
    return {
        'normalized': normalized,
        'moving_avg': ma,
        'formatted_currency': format_currency(12500000),
        'percentage_change': change
    }

if __name__ == "__main__":
    example_usage()