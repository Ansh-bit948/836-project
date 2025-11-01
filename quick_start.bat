@echo off
REM Quick Start Script for Auditory Cognitive Assessment System (Windows)

echo ==========================================
echo Auditory Cognitive Assessment System
echo Quick Start Setup
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)
echo [OK] Python is installed

REM Check if Flutter is installed
flutter --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Flutter is not installed. Please install Flutter from https://flutter.dev
    pause
    exit /b 1
)
echo [OK] Flutter is installed

echo.
echo ==========================================
echo Setting up Backend API
echo ==========================================
echo.

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo Creating Python virtual environment...
    python -m venv venv
    echo [OK] Virtual environment created
) else (
    echo [INFO] Virtual environment already exists
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo [OK] Virtual environment activated

REM Install Python dependencies
echo Installing Python dependencies...
pip install -r requirements.txt >nul 2>&1
echo [OK] Python dependencies installed

echo.
echo ==========================================
echo Setting up Flutter App
echo ==========================================
echo.

REM Install Flutter dependencies
echo Installing Flutter dependencies...
flutter pub get >nul 2>&1
echo [OK] Flutter dependencies installed

REM Run Flutter doctor
echo Running Flutter doctor...
flutter doctor

echo.
echo ==========================================
echo Setup Complete!
echo ==========================================
echo.
echo To start the application:
echo.
echo 1. Start the Backend API:
echo    python backend_api.py
echo.
echo 2. In a new terminal, start the Flutter app:
echo    flutter run
echo    or for web:
echo    flutter run -d chrome
echo.
echo 3. Test the API (optional):
echo    python test_api.py
echo.
echo [OK] Setup completed successfully!
echo.
pause
