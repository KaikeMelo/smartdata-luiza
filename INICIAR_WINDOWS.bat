@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo SmartData - Projeto da Luiza
where py >nul 2>nul
if errorlevel 1 (
  python --version >nul 2>nul
  if errorlevel 1 (
    echo Instale Python 3.11 ou 3.12 e marque Add Python to PATH.
    pause
    exit /b 1
  )
  if not exist ".venv\Scripts\python.exe" python -m venv .venv
) else (
  if not exist ".venv\Scripts\python.exe" py -3 -m venv .venv
)
if not exist ".venv\Scripts\python.exe" goto erro
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto erro
".venv\Scripts\python.exe" -m streamlit run app.py
if errorlevel 1 goto erro
exit /b 0
:erro
echo Nao foi possivel iniciar. Consulte README.md.
pause
exit /b 1
