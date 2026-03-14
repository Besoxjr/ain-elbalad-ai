@echo off
chcp 65001 >nul
echo ========================================
echo تدريب النموذج على الصور من سطح المكتب
echo Training Model from Desktop Images
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install training requirements if needed
echo Installing/updating training requirements...
python -m pip install -q --upgrade pip
python -m pip install -q torch torchvision transformers pillow scikit-learn tqdm

echo.
echo ========================================
echo Starting training...
echo ========================================
echo.

REM Run training script
python train_custom_model.py

echo.
echo ========================================
echo Training completed!
echo ========================================
pause

