# Sentimen Barbershop (Flask + MySQL)

Petunjuk singkat untuk menjalankan aplikasi lokal:

1. Buat virtualenv dan install dependency:

```bash
python -m venv .venv
source .venv/bin/activate  # windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Siapkan database MySQL dan ubah `DATABASE_URI` di `.env` (salin dari `.env.example`).

3. Letakkan file model `model_sentimen_barber.pkl` dan `tfidf_vectorizer.pkl` di folder proyek atau ubah path di `.env`.

4. Jalankan server:

```bash
python app.py
```

5. Buka browser di http://127.0.0.1:5000

## Perintah Berguna (tes & docker)

- Jalankan unit tests:

```bash
pytest
```

- Jalankan skrip cek model:

```bash
python tools/check_model.py
```

- Build dan jalankan menggunakan Docker (opsional):

```bash
docker build -t sentimen-barbershop .
docker run -p 5000:5000 --env-file .env sentimen-barbershop
```

## Menjalankan pada Windows + Laragon (sederhana)

Jika Anda memakai Laragon (MySQL lokal), langkah singkat:

1. Buka Laragon -> Start All (pastikan MySQL berjalan).
2. Salin `.env.example` menjadi `.env` dan sesuaikan bila perlu. Contoh default untuk Laragon:

```
DATABASE_URI=mysql+pymysql://root:@127.0.0.1:3306/barbershop_db
MODEL_PATH=C:\Users\LENOVO\Documents\KAMPUS\SEMESTER 5\barbershop_sentimen\model_sentimen_barber.pkl
VECT_PATH=C:\Users\LENOVO\Documents\KAMPUS\SEMESTER 5\barbershop_sentimen\tfidf_vectorizer.pkl
```

3. Buat database (opsional) otomatis lewat skrip helper:

```bash
python tools/create_mysql_db.py
```

4. Aktifkan virtualenv dan jalankan (Windows):

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Atau pakai `run_windows.bat` untuk menjalankan server langsung.

## Catatan CI

- Workflow GitHub Actions akan menjalankan `pytest` pada push dan pull request.

