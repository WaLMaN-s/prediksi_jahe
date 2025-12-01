from flask import Flask, render_template, request, redirect, url_for, jsonify
import os
from datetime import datetime
import json

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key-here'  # In production, use a proper secret key
    
    # Routes - Removed authentication requirement
    @app.route('/')
    def index():
        return redirect(url_for('dashboard'))
    
    @app.route('/dashboard')
    def dashboard():
        return render_template('dashboard.html')
    
    @app.route('/prediction')
    def prediction():
        return render_template('prediction.html')
    
    @app.route('/analysis')
    def analysis():
        return render_template('analysis.html')
    
    @app.route('/weather')
    def weather():
        return render_template('weather.html')
    
    # API routes for data
    @app.route('/api/historical_data')
    def historical_data():
        # This would normally fetch from CSV or database
        # For now, return mock data
        data = []
        for i in range(30):
            date = datetime.now().date()
            data.append({
                'date': (date.strftime('%Y-%m-%d')),
                'price': 15000 + (i * 100) + (i % 3) * 500
            })
        return jsonify(data)
    
    @app.route('/api/predict', methods=['POST'])
    def predict():
        # This would normally call the prediction model
        # For now, return mock prediction
        prediction = {
            'predicted_price': 18500,
            'confidence': 0.85,
            'next_7_days': [
                {'day': i+1, 'price': 18500 + (i*50) + ((i+1) % 3)*100} 
                for i in range(7)
            ]
        }
        return jsonify(prediction)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)