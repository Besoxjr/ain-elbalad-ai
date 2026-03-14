@echo off
echo ========================================
echo Trash Classification Model Training
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo Installing training dependencies...
pip install -r requirements_training.txt

echo.
echo Starting training...
echo.
python train_trash_model.py

if errorlevel 1 (
    echo.
    echo Training failed. Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Training completed successfully!
echo ========================================
echo.
echo To use the trained model:
echo 1. Open app.py
echo 2. Change: CUSTOM_MODEL_PATH = None
echo    To:     CUSTOM_MODEL_PATH = "models/trash_classifier"
echo 3. Restart the Flask app
echo.
pause

