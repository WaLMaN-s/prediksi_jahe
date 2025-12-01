import numpy as np
import joblib
import pandas as pd
from rnn_model_simple import GingerPriceRNN
import os

class GingerPricePredictor:
    def __init__(self, model_path='models/saved_model.h5', scaler_path='models/scaler.pkl'):
        """
        Initialize the predictor with a trained model and scaler
        """
        self.model = GingerPriceRNN((60, 4))  # Assuming 60-day sequences with 4 features
        self.model.load_model(model_path)
        self.scaler = joblib.load(scaler_path)
        
    def predict_price(self, input_data):
        """
        Predict ginger price based on input data
        input_data: array-like, shape (sequence_length, n_features)
        """
        # Normalize input data
        input_scaled = self.scaler.transform(input_data)
        
        # Reshape for prediction (add batch dimension)
        input_reshaped = input_scaled.reshape(1, input_scaled.shape[0], input_scaled.shape[1])
        
        # Make prediction
        prediction_scaled = self.model.predict(input_reshaped)
        
        # Note: In a real scenario, we'd need to inverse transform the output
        # For this example, we'll return the prediction as is
        return prediction_scaled[0][0]
    
    def predict_next_days(self, initial_data, n_days=7):
        """
        Predict prices for the next n days
        initial_data: array-like, shape (sequence_length, n_features)
        """
        predictions = []
        current_sequence = initial_data.copy()
        
        for _ in range(n_days):
            # Predict next day
            next_pred = self.predict_price(current_sequence)
            predictions.append(next_pred)
            
            # Update sequence by removing first element and adding prediction
            # Note: This is a simplified approach. In reality, you'd need to 
            # update all features, not just the price
            next_row = current_sequence[-1].copy()
            # For simplicity, we'll just keep the same weather data for the next day
            # In a real system, you'd need weather forecasts
            current_sequence = np.vstack([current_sequence[1:], next_row])
        
        return predictions

# Example usage
def example_usage():
    """
    Example of how to use the predictor
    """
    # Create mock data for demonstration
    np.random.seed(42)
    sequence_length = 60
    n_features = 4  # harga, suhu, kelembaban, curah_hujan
    
    # Create mock sequence data
    mock_data = np.random.rand(sequence_length, n_features)
    
    # Initialize predictor
    try:
        predictor = GingerPricePredictor()
        
        # Make single prediction
        single_pred = predictor.predict_price(mock_data)
        print(f"Single prediction: {single_pred}")
        
        # Make multi-day prediction
        multi_pred = predictor.predict_next_days(mock_data, n_days=7)
        print(f"Next 7 days predictions: {multi_pred}")
        
        return single_pred, multi_pred
    except Exception as e:
        print(f"Error loading model: {e}")
        print("Model may not be trained yet. Please run train_model.py first.")
        return None, None

if __name__ == "__main__":
    example_usage()