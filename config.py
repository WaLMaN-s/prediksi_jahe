import os
from dotenv import load_dotenv

load_dotenv()

# Users for authentication (without database)
USERS = {
    'admin': 'admin123',
    'user1': 'password1',
    'user2': 'password2'
}

# API Configuration
OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY', 'your_openweather_api_key_here')
WEATHER_API_URL = 'http://api.openweathermap.org/data/2.5/weather'

# Model Configuration
MODEL_PATH = 'models/saved_model.h5'
SCALER_PATH = 'models/scaler.pkl'

# Data Paths
HISTORICAL_DATA_PATH = 'data/harga_jahe_2020_2024.csv'
WEATHER_DATA_PATH = 'data/data_cuaca.csv'
PREDICTION_OUTPUT_PATH = 'data/hasil_prediksi.csv'

# App Configuration
class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
    SESSION_TYPE = 'filesystem'