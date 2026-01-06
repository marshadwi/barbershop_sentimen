@echo off
REM Simple helper to activate venv and run the Flask app on Windows
if exist .venv\Scripts\activate (
  call .venv\Scripts\activate
) else (
  echo Virtual environment not found. Create one with:
  echo python -m venv .venv
  goto :EOF
)
echo Running app.py ...
python app.py
