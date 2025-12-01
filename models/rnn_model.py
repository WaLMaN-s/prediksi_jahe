import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam
import numpy as np

class GingerPriceRNN:
    def __init__(self, input_shape, learning_rate=0.001):
        self.model = self._build_model(input_shape)
        self.model.compile(
            optimizer=Adam(learning_rate=learning_rate),
            loss='mse',
            metrics=['mae']
        )
    
    def _build_model(self, input_shape):
        """
        Build RNN model using LSTM layers for ginger price prediction
        """
        model = Sequential([
            LSTM(50, return_sequences=True, input_shape=input_shape),
            Dropout(0.2),
            LSTM(50, return_sequences=True),
            Dropout(0.2),
            LSTM(50),
            Dropout(0.2),
            Dense(25),
            Dense(1)
        ])
        
        return model
    
    def train(self, X_train, y_train, X_val, y_val, epochs=100, batch_size=32):
        """
        Train the model
        """
        history = self.model.fit(
            X_train, y_train,
            validation_data=(X_val, y_val),
            epochs=epochs,
            batch_size=batch_size,
            verbose=1
        )
        return history
    
    def predict(self, X):
        """
        Make predictions
        """
        return self.model.predict(X)
    
    def save_model(self, filepath):
        """
        Save the trained model
        """
        self.model.save(filepath)
    
    def load_model(self, filepath):
        """
        Load a pre-trained model
        """
        self.model = tf.keras.models.load_model(filepath)