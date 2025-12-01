from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from config import USERS
import os
from datetime import datetime
import json

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')
    
    # Routes
    @app.route('/')
    def index():
        if 'username' not in session:
            return redirect(url_for('login'))
        return redirect(url_for('dashboard'))
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']
            
            if username in USERS and USERS[username] == password:
                session['username'] = username
                return redirect(url_for('dashboard'))
            else:
                return render_template('login.html', error='Invalid credentials')
        
        return render_template('login.html')
    
    @app.route('/logout')
    def logout():
        session.pop('username', None)
        return redirect(url_for('login'))
    
    @app.route('/dashboard')
    def dashboard():
        if 'username' not in session:
            return redirect(url_for('login'))
        return render_template('dashboard.html', username=session['username'])
    
    @app.route('/prediction')
    def prediction():
        if 'username' not in session:
            return redirect(url_for('login'))
        return render_template('prediction.html', username=session['username'])
    
    @app.route('/analysis')
    def analysis():
        if 'username' not in session:
            return redirect(url_for('login'))
        return render_template('analysis.html', username=session['username'])
    
    @app.route('/weather')
    def weather():
        if 'username' not in session:
            return redirect(url_for('login'))
        return render_template('weather.html', username=session['username'])
    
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