import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import train_test_split
import joblib
from rnn_model_simple import GingerPriceRNN
from utils.data_loader import DataLoader

def create_sequences(data, target, sequence_length):
    """
    Create sequences for RNN training
    """
    X, y = [], []
    for i in range(len(data) - sequence_length):
        X.append(data[i:(i + sequence_length)])
        y.append(target[i + sequence_length])
    return np.array(X), np.array(y)

def train_ginger_price_model():
    """
    Train the ginger price prediction model
    """
    # Load data
    data_loader = DataLoader()
    df = data_loader.load_historical_data()
    
    # Prepare features and target
    # For this example, we'll use price as both feature and target
    # In a real application, you would include weather data as additional features
    features = ['harga', 'suhu', 'kelembaban', 'curah_hujan']  # Example features
    
    # Create mock data for demonstration since we don't have the actual data files yet
    print("Creating mock data for demonstration...")
    dates = pd.date_range(start='2020-01-01', end='2024-01-01', freq='D')
    n_samples = len(dates)
    
    # Generate mock data
    np.random.seed(42)
    harga = 15000 + np.cumsum(np.random.normal(0, 100, n_samples)) + 500 * np.sin(np.arange(n_samples) * 2 * np.pi / 365.25)
    suhu = 25 + 5 * np.sin(np.arange(n_samples) * 2 * np.pi / 365.25) + np.random.normal(0, 2, n_samples)
    kelembaban = 70 + 10 * np.sin(np.arange(n_samples) * 2 * np.pi / 365.25) + np.random.normal(0, 5, n_samples)
    curah_hujan = np.abs(20 + 10 * np.sin(np.arange(n_samples) * 2 * np.pi / 365.25) + np.random.normal(0, 8, n_samples))
    
    df = pd.DataFrame({
        'tanggal': dates,
        'harga': harga,
        'suhu': suhu,
        'kelembaban': kelembaban,
        'curah_hujan': curah_hujan
    })
    
    # Normalize the data
    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(df[features])
    
    # Prepare sequences
    sequence_length = 60  # Use 60 days of data to predict the next day
    X, y = create_sequences(scaled_data, df['harga'].values, sequence_length)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    X_train, X_val, y_train, y_val = train_test_split(X_train, y_train, test_size=0.2, random_state=42)
    
    # Create and train model
    model = GingerPriceRNN(input_shape=(X_train.shape[1], X_train.shape[2]))
    
    print("Training model...")
    history = model.train(X_train, y_train, X_val, y_val, epochs=50, batch_size=32)
    
    # Evaluate model
    train_loss, train_mae = model.model.evaluate(X_train, y_train, verbose=0)
    val_loss, val_mae = model.model.evaluate(X_val, y_val, verbose=0)
    test_loss, test_mae = model.model.evaluate(X_test, y_test, verbose=0)
    
    print(f"Training MAE: {train_mae}")
    print(f"Validation MAE: {val_mae}")
    print(f"Test MAE: {test_mae}")
    
    # Save model and scaler
    model_dir = 'models'
    os.makedirs(model_dir, exist_ok=True)
    
    model.save_model(os.path.join(model_dir, 'saved_model.h5'))
    joblib.dump(scaler, os.path.join(model_dir, 'scaler.pkl'))
    
    print("Model and scaler saved successfully!")
    
    return model, scaler, history

if __name__ == "__main__":
    model, scaler, history = train_ginger_price_model()