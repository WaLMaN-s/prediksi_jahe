import requests
import json
from datetime import datetime
from config import OPENWEATHER_API_KEY, WEATHER_API_URL
import pandas as pd

class WeatherAPI:
    def __init__(self):
        """
        Initialize weather API client
        """
        self.api_key = OPENWEATHER_API_KEY
        self.base_url = WEATHER_API_URL
    
    def get_current_weather(self, city="Jakarta", country_code="ID"):
        """
        Get current weather for a specific location
        """
        params = {
            'q': f"{city},{country_code}",
            'appid': self.api_key,
            'units': 'metric'  # Use Celsius
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            
            data = response.json()
            weather_info = {
                'city': data['name'],
                'country': data['sys']['country'],
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'description': data['weather'][0]['description'],
                'wind_speed': data['wind']['speed'],
                'timestamp': datetime.now()
            }
            
            return weather_info
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather data: {e}")
            return None
        except KeyError as e:
            print(f"Error parsing weather data: {e}")
            return None
    
    def get_forecast(self, city="Jakarta", country_code="ID", days=5):
        """
        Get weather forecast for the next few days
        Note: This uses a different endpoint in OpenWeatherMap
        """
        forecast_url = "http://api.openweathermap.org/data/2.5/forecast"
        params = {
            'q': f"{city},{country_code}",
            'appid': self.api_key,
            'units': 'metric'
        }
        
        try:
            response = requests.get(forecast_url, params=params)
            response.raise_for_status()
            
            data = response.json()
            forecasts = []
            
            # Process forecast data (every 3 hours for 5 days)
            for item in data['list'][:days*8]:  # 8 entries per day (3-hour intervals)
                forecast = {
                    'datetime': datetime.fromtimestamp(item['dt']),
                    'temperature': item['main']['temp'],
                    'humidity': item['main']['humidity'],
                    'description': item['weather'][0]['description'],
                    'wind_speed': item['wind']['speed'],
                    'rain': item.get('rain', {}).get('3h', 0)  # Rain in last 3 hours
                }
                forecasts.append(forecast)
            
            return forecasts
        except requests.exceptions.RequestException as e:
            print(f"Error fetching forecast data: {e}")
            return []
        except KeyError as e:
            print(f"Error parsing forecast data: {e}")
            return []
    
    def format_weather_data(self, weather_info):
        """
        Format weather data to match our internal structure
        """
        if not weather_info:
            return None
            
        formatted_data = {
            'tanggal': weather_info['timestamp'].strftime('%Y-%m-%d'),
            'suhu': weather_info['temperature'],
            'kelembaban': weather_info['humidity'],
            'tekanan': weather_info['pressure'],
            'kecepatan_angin': weather_info['wind_speed'],
            'deskripsi': weather_info['description']
        }
        
        return formatted_data
    
    def get_historical_weather(self, start_date, end_date, city="Jakarta"):
        """
        For demonstration purposes, since OpenWeatherMap doesn't provide 
        free historical data, we'll generate mock historical weather data
        based on the date range
        """
        print(f"Generating mock historical weather data from {start_date} to {end_date}")
        
        # Generate date range
        date_range = pd.date_range(start=start_date, end=end_date, freq='D')
        
        # Generate mock weather data
        import numpy as np
        np.random.seed(42)
        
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
        humidity = np.clip(humidity, 30, 95)
        
        # Rainfall with seasonal patterns
        seasonal_rain = 20 * np.abs(np.sin(2 * np.pi * np.arange(len(date_range)) / 365.25 + np.pi/2))
        rain_noise = np.random.exponential(5, len(date_range))
        rainfall = seasonal_rain + rain_noise
        
        df = pd.DataFrame({
            'tanggal': date_range,
            'suhu': np.round(temperatures, 2),
            'kelembaban': np.round(humidity, 2),
            'curah_hujan': np.round(rainfall, 2)
        })
        
        return df

# Example usage
def example_usage():
    """
    Example of how to use the weather API
    """
    weather_api = WeatherAPI()
    
    # Get current weather
    current_weather = weather_api.get_current_weather()
    if current_weather:
        print("Current Weather:")
        print(f"City: {current_weather['city']}")
        print(f"Temperature: {current_weather['temperature']}°C")
        print(f"Humidity: {current_weather['humidity']}%")
        print(f"Description: {current_weather['description']}")
    
    # Get forecast
    forecast = weather_api.get_forecast(days=3)
    if forecast:
        print(f"\n3-Day Forecast (first few entries):")
        for i, item in enumerate(forecast[:9]):  # Show first 9 entries (3 days * 3-hour intervals)
            print(f"{item['datetime']}: {item['temperature']}°C, {item['description']}")
    
    return current_weather, forecast

if __name__ == "__main__":
    example_usage()