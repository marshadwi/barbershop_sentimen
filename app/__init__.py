import os
from flask import Flask
from dotenv import load_dotenv

from .models import db


def create_app():
    """Buat dan konfigurasikan Flask app.

    Menetapkan template_folder dan static_folder menggunakan path absolut
    agar Flask dapat menemukan `templates/` dan `static/` di root proyek.
    """
    load_dotenv()
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    template_dir = os.path.join(base_dir, 'templates')
    static_dir = os.path.join(base_dir, 'static')

    app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

    # Konfigurasi database: gunakan env atau fallback sqlite untuk pengembangan
    mysql_uri = os.getenv('DATABASE_URI')
    if mysql_uri:
        app.config['SQLALCHEMY_DATABASE_URI'] = mysql_uri
    else:
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dev.db'

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    # Buat tabel jika belum ada (pengembangan)
    with app.app_context():
        db.create_all()

    # Register routes
    from .routes import main_bp

    app.register_blueprint(main_bp)

    return app
