# PREDIKSI HARGA JAHE BERBASIS WEB MENGGUNAKAN RECURRENT NEURAL NETWORK (RNN) DENGAN INTEGRASI API CUACA DAN DASHBOARD ANALITIK INTERAKTIF

## Deskripsi Proyek
Aplikasi web ini dirancang untuk memprediksi harga jahe berdasarkan data historis dan data cuaca menggunakan model Recurrent Neural Network (RNN). Aplikasi dilengkapi dengan dashboard analitik interaktif dan integrasi API cuaca untuk memberikan prediksi yang akurat.

## Struktur Proyek
```
├── app.py                          # File utama Flask application
├── config.py                       # Konfigurasi (API keys, settings)
├── requirements.txt                # Dependencies Python
├── .env                           # Environment variables (API keys)
├── README.md                      # Dokumentasi proyek
│
├── data/                          # Folder data CSV
│   ├── harga_jahe_2020_2024.csv  # Data harga jahe historis
│   ├── data_cuaca.csv            # Data cuaca historis
│   └── hasil_prediksi.csv        # Hasil prediksi (auto-generated)
│
├── models/                        # Folder model ML
│   ├── rnn_model.py              # Script model RNN
│   ├── train_model.py            # Script training
│   ├── predict.py                # Script prediksi
│   └── saved_model.h5            # Model yang sudah ditraining
│
├── utils/                         # Helper functions
│   ├── data_loader.py            # Load & preprocess CSV
│   ├── weather_api.py            # API cuaca (OpenWeatherMap/BMKG)
│   └── helpers.py                # Fungsi helper umum
│
├── static/                        # File statis
│   ├── css/
│   │   └── style.css             # Style CSS utama
│   │
│   ├── js/
│   │   ├── main.js               # JavaScript utama
│   │   ├── chart-handler.js      # Handle Chart.js
│   │   └── csv-handler.js        # Handle CSV upload
│   │
│   └── images/
│       ├── logo.png
│       └── jahe-gajah.jpg
│
└── templates/                     # Template Jinja2
    ├── base.html                 # Template dasar
    ├── login.html                # Halaman login
    ├── dashboard.html            # Dashboard utama
    ├── prediction.html           # Halaman prediksi
    ├── analysis.html             # Halaman analisis
    └── weather.html              # Halaman cuaca
```

## Instalasi dan Penggunaan

1. Clone repository ini
2. Buat virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # atau
   venv\Scripts\activate  # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Buat file `.env` dan isi dengan API keys Anda
5. Jalankan aplikasi:
   ```bash
   python app.py
   ```

## Fitur Utama
- Sistem autentikasi sederhana (tanpa database)
- Dashboard analitik interaktif
- Prediksi harga jahe menggunakan model RNN
- Integrasi API cuaca
- Upload data CSV untuk analisis
- Visualisasi data menggunakan Chart.js

## Teknologi yang Digunakan
- Flask (Python web framework)
- TensorFlow/Keras (untuk model RNN)
- Chart.js (untuk visualisasi)
- Pandas (untuk pengolahan data)
- Requests (untuk API calls)
- OpenWeatherMap API (data cuaca)