"""
Entrypoint kecil: buat aplikasi Flask dari paket `app`.
File ini tetap sederhana agar mudah dipelajari oleh pemula.
"""
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, port=5000)