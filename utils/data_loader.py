import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

class DataLoader:
    def __init__(self, data_dir='data'):
        """
        Initialize data loader with path to data directory
        """
        self.data_dir = data_dir
        
    def load_historical_data(self, filename='harga_jahe_2020_2024.csv'):
        """
        Load historical ginger price data
        """
        filepath = os.path.join(self.data_dir, filename)
        
        # If the file doesn't exist, create mock data for demonstration
        if not os.path.exists(filepath):
            print(f"File {filepath} not found. Creating mock data...")
            return self.create_mock_historical_data(filepath)
        
        # Load existing data
        try:
            df = pd.read_csv(filepath)
            # Ensure date column is in datetime format
            if 'tanggal' in df.columns:
                df['tanggal'] = pd.to_datetime(df['tanggal'])
            return df
        except Exception as e:
            print(f"Error loading historical data: {e}")
            return self.create_mock_historical_data(filepath)
    
    def load_weather_data(self, filename='data_cuaca.csv'):
        """
        Load weather data
        """
        filepath = os.path.join(self.data_dir, filename)
        
        # If the file doesn't exist, create mock data for demonstration
        if not os.path.exists(filepath):
            print(f"File {filepath} not found. Creating mock weather data...")
            return self.create_mock_weather_data(filepath)
        
        # Load existing data
        try:
            df = pd.read_csv(filepath)
            # Ensure date column is in datetime format
            if 'tanggal' in df.columns:
                df['tanggal'] = pd.to_datetime(df['tanggal'])
            return df
        except Exception as e:
            print(f"Error loading weather data: {e}")
            return self.create_mock_weather_data(filepath)
    
    def create_mock_historical_data(self, filepath):
        """
        Create mock historical ginger price data
        """
        print("Creating mock historical ginger price data...")
        
        # Generate date range from 2020 to 2024
        start_date = datetime(2020, 1, 1)
        end_date = datetime(2024, 1, 1)
        date_range = pd.date_range(start=start_date, end=end_date, freq='D')
        
        # Generate mock price data with seasonal patterns
        np.random.seed(42)
        base_price = 15000
        trend = np.linspace(0, 3000, len(date_range))  # General upward trend
        seasonal = 2000 * np.sin(2 * np.pi * np.arange(len(date_range)) / 365.25)  # Seasonal variation
        noise = np.random.normal(0, 300, len(date_range))  # Random noise
        
        prices = base_price + trend + seasonal + noise
        prices = np.clip(prices, 10000, 30000)  # Ensure prices are within reasonable range
        
        df = pd.DataFrame({
            'tanggal': date_range,
            'harga': np.round(prices, 2)
        })
        
        # Save to CSV
        df.to_csv(filepath, index=False)
        print(f"Mock historical data saved to {filepath}")
        
        return df
    
    def create_mock_weather_data(self, filepath):
        """
        Create mock weather data
        """
        print("Creating mock weather data...")
        
        # Generate date range from 2020 to 2024
        start_date = datetime(2020, 1, 1)
        end_date = datetime(2024, 1, 1)
        date_range = pd.date_range(start=start_date, end=end_date, freq='D')
        
        # Generate mock weather data
        np.random.seed(123)
        
        # Temperature with seasonal variation
        base_temp = 26
        seasonal_temp = 4 * np.sin(2 * np.pi * np.arange(len(date_range)) / 365.25)
        temp_noise = np.random.normal(0, 1, len(date_range))
        temperatures = base_temp + seasonal_temp + temp_noise
        
        # Humidity with seasonal variation
        base_humidity = 70
        seasonal_humidity = 10 * np.sin(2 * np.pi * np.arange(len(date_range)) / 365.25 + np.pi)
        humidity_noise = np.random.normal(0, 3, len(date_range))
        humidity = base_humidity + seasonal_humidity + humidity_noise
        humidity = np.clip(humidity, 30, 95)  # Ensure humidity is within reasonable range
        
        # Rainfall with seasonal patterns (more rain in certain seasons)
        seasonal_rain = 20 * np.abs(np.sin(2 * np.pi * np.arange(len(date_range)) / 365.25 + np.pi/2))
        rain_noise = np.random.exponential(5, len(date_range))
        rainfall = seasonal_rain + rain_noise
        
        df = pd.DataFrame({
            'tanggal': date_range,
            'suhu': np.round(temperatures, 2),
            'kelembaban': np.round(humidity, 2),
            'curah_hujan': np.round(rainfall, 2)
        })
        
        # Save to CSV
        df.to_csv(filepath, index=False)
        print(f"Mock weather data saved to {filepath}")
        
        return df
    
    def combine_data(self):
        """
        Combine historical price and weather data
        """
        price_df = self.load_historical_data()
        weather_df = self.load_weather_data()
        
        # Merge on date
        combined_df = pd.merge(price_df, weather_df, on='tanggal', how='inner')
        
        return combined_df
    
    def save_prediction_result(self, predictions, filename='hasil_prediksi.csv'):
        """
        Save prediction results to CSV
        """
        filepath = os.path.join(self.data_dir, filename)
        
        # Create DataFrame with prediction results
        dates = pd.date_range(start=datetime.now(), periods=len(predictions), freq='D')
        df = pd.DataFrame({
            'tanggal': dates,
            'harga_prediksi': predictions
        })
        
        # Save to CSV
        df.to_csv(filepath, index=False)
        print(f"Prediction results saved to {filepath}")
        
        return df