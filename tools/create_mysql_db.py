"""Create MySQL database if it does not exist using DATABASE_URI in .env
Usage:
  python tools/create_mysql_db.py

This script parses DATABASE_URI environment variable (SQLAlchemy URL)
and attempts to connect to the server and create the database name part.
"""
import os
from dotenv import load_dotenv

load_dotenv()
DATABASE_URI = os.getenv('DATABASE_URI')

def main():
    if not DATABASE_URI:
        print('DATABASE_URI kosong di .env — tidak ada tindakan.')
        return

    try:
        from sqlalchemy.engine.url import make_url
        url = make_url(DATABASE_URI)
    except Exception as e:
        print('Gagal parse DATABASE_URI:', e)
        return

    # Extract database name and build a connect string without database
    db_name = url.database
    if not db_name:
        print('DATABASE_URI tidak berisi nama database. Contoh: mysql+pymysql://user:pass@host:3306/dbname')
        return

    # create a URL with blank database to connect to server
    url = url.set(database='')

    # connect using pymysql or SQLAlchemy engine raw connection
    try:
        import pymysql
        # build connection parameters
        host = url.host or '127.0.0.1'
        port = url.port or 3306
        user = url.username or 'root'
        password = url.password or ''

        conn = pymysql.connect(host=host, port=int(port), user=user, password=password)
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        print('Database created or already exists:', db_name)
        cursor.close()
        conn.close()
    except Exception as e:
        print('Gagal membuat database:', e)

if __name__ == '__main__':
    main()
