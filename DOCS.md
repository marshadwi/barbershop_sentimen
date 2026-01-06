# Dokumentasi Proyek - Sentimen Barbershop

Panduan ini ditulis dalam Bahasa Indonesia, ditujukan untuk pemula. Berisi penjelasan tiap file, variabel, fungsi, class, dan cara menjalankan aplikasi.

---

## Ringkasan Singkat
- Aplikasi ini adalah web service sederhana menggunakan Flask untuk menganalisis sentimen ulasan barbershop.
- Model ML (joblib) dan TF-IDF vectorizer digunakan untuk memprediksi sentimen.
- Hasil prediksi disimpan ke database melalui SQLAlchemy (default: sqlite saat `DATABASE_URI` kosong).
- Frontend sederhana dibuat dengan HTML/Bootstrap di `templates/index.html`.

## Struktur Proyek (file penting)

- `app.py` : Entry point, memanggil `create_app()` dari paket `app`.
- `app/__init__.py` : Factory `create_app()` yang membuat instance Flask, konfigurasi DB, dan register blueprint.
- `app/models.py` : Model database `Analysis` (SQLAlchemy).
- `app/services.py` : Logika pemuatan model, pra-pemrosesan, prediksi, dan fungsi menyimpan hasil.
- `app/routes.py` : Blueprint dengan route `/` (frontend), `/predict` (API POST), dan `/history` (menampilkan riwayat).
- `templates/index.html` : Halaman user interface.
- `static/js/app.js` dan `static/css/style.css` : Javascript frontend dan style sederhana.
- `.env` : File konfigurasi environment (MODEL_PATH, VECT_PATH, DATABASE_URI).
- `requirements.txt` : Paket Python yang dibutuhkan.

---

## File-by-file (penjelasan mudah)

1) `app.py`
- Bertugas: menjalankan server jika file ini dijalankan langsung (`python app.py`).
- Di sini kita memanggil `create_app()` untuk membuat Flask app yang terstruktur.

2) `app/__init__.py`
- Fungsi `create_app()` membuat objek Flask, membaca environment dengan `python-dotenv`, mengatur `SQLALCHEMY_DATABASE_URI`, menginisialisasi `db`, lalu mendaftarkan blueprint `main_bp` dari `app/routes.py`.
- Konsep: factory function => fungsi yang mengembalikan objek aplikasi.

3) `app/models.py`
- `db = SQLAlchemy()` : instance SQLAlchemy yang dipakai di seluruh paket.
- `class Analysis(db.Model)` : ini adalah class model database yang mewakili tabel `analyses`.
  - `id`: primary key integer
  - `review`: teks asli ulasan
  - `clean_review`: ulasan setelah prapemrosesan
  - `sentiment`: string 'POSITIF'/'NEGATIF'
  - `created_at`: waktu pembuatan
- `to_dict()`: method untuk mengembalikan data dalam bentuk dictionary (berguna saat mengirim JSON).

4) `app/services.py` (logika penting)
- `load_model()` : memuat `joblib` model dan vectorizer dari path yang di-set di `.env` atau path default.
  - Variabel module-level `_MODEL` dan `_VECT` menyimpan model dan vectorizer setelah dimuat.
- `prapemrosesan(text)` : fungsi yang membersihkan teks (lowercase, hilangkan non- huruf), lalu melakukan stemming menggunakan Sastrawi.
- `predict_text(review)` : memanggil `load_model()`, melakukan prapemrosesan, mentransform teks dengan `_VECT` dan memanggil `_MODEL.predict`. Mengembalikan tuple `(label, clean_text)`.
- `save_result(review, clean_review, sentiment)` : menyimpan hasil ke database menggunakan SQLAlchemy.

5) `app/routes.py`
- `main_bp = Blueprint('main', __name__)` : blueprint adalah cara memecah kumpulan route di Flask.
- Routes:
  - `/` (GET): mengembalikan `index.html` ke browser.
  - `/predict` (POST): menerima `review` (JSON atau form), memanggil `predict_text()` dan menyimpan hasil via `save_result()`.
  - `/history` (GET): mengembalikan JSON daftar analisis terbaru.

6) Frontend
- `templates/index.html` : form untuk memasukkan ulasan.
- `static/js/app.js` : mengirim request POST ke `/predict` dan memuat `/history`.

---

## Konsep Python Dasar (penjelasan singkat untuk pemula)

- Variabel: tempat menyimpan data. Contoh: `x = 5` atau `review = 'bagus'`.
- Tipe data dasar: `int`, `float`, `str` (string), `bool` (True/False), `list`, `dict` (kamus).
- Function (fungsi): blok kode yang dapat dipanggil berkali-kali. Contoh:

```python
def tambah(a, b):
    return a + b

hasil = tambah(2, 3)  # hasil = 5
```

- Class: blueprint untuk membuat object. `class Analysis(db.Model):` membuat struktur data dan perilaku untuk objek analisis.
- Import: `from module import name` mengambil fungsi/class/variabel dari file lain.
- Decorator (contoh `@app.route('/')`): memberi metadata atau mengubah perilaku fungsi; di Flask, `@app.route` mendaftarkan fungsi sebagai route.

---

## Cara Menjalankan (langkah demi langkah)

1) Buat virtualenv, aktifkan, dan install requirements:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

2) Pastikan file model Anda ada di path yang disebutkan di `.env`. Saya telah menambahkan `.env` dengan path yang Anda sebutkan.

3) Jika ingin pakai MySQL, isi `DATABASE_URI` di `.env`:

```
DATABASE_URI=mysql+pymysql://user:password@host:3306/dbname
```

Jika dibiarkan kosong, aplikasi akan pakai `sqlite:///dev.db`.

4) Jalankan server:

```bash
python app.py
```

5) Buka: http://127.0.0.1:5000

---

## Troubleshooting cepat

- Error: `ModuleNotFoundError` untuk paket seperti `Sastrawi` atau `Flask-SQLAlchemy` → jalankan `pip install -r requirements.txt`.
- Error memuat model (`joblib`): periksa path di `.env`, pastikan file `.pkl` ada.
- Jika prediksi selalu `UNKNOWN`, berarti model tidak dimuat — periksa log server saat startup.

---

## Contoh alur eksekusi (sederhana)

1. User buka `/` dan submit ulasan.
2. Frontend kirim POST `/predict` dengan JSON `{"review": "pelayanannya bagus"}`.
3. `app/routes.py` menerima request, memanggil `predict_text()` di `app/services.py`.
4. `predict_text()` memanggil `load_model()` (jika belum diload), lalu `prapemrosesan()`, lalu `model.predict()`.
5. Hasil dikembalikan ke route, route menyimpan hasil ke DB dan mengembalikan JSON.

---

Jika ada bagian yang Anda inginkan dijelaskan lebih rinci (mis. bagaimana TF-IDF bekerja, apa itu joblib, atau contoh perhitungan manual), beri tahu saya bagian mana yang mau diperdalam.

Dokumentasi dibuat ringkas tetapi lengkap untuk memulai dan belajar. Selanjutnya Anda bisa meminta pendalaman bagian tertentu.
