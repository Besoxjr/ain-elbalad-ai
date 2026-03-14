# عين البلد - AIN AL BALAD

A professional AI-powered web application for image analysis, classification, and multilingual captioning.

## Features

- **Accurate AI Classification**: Detects and classifies objects, people, and tools in uploaded images
- **Multilingual Captioning**: Automatically generates captions in English, Arabic, and Egyptian colloquial Arabic
- **Bilingual Interface**: Switch between Arabic (Egyptian dialect) and English
- **User Input**: Add location and additional notes to each analysis
- **Detailed Analysis**: Comprehensive breakdown of detected classes with confidence scores
- **Professional UI**: Modern, responsive, and user-friendly interface

## Technology Stack

- **Backend**: Flask (Python)
- **AI Models**: 
  - Vision Transformer (ViT) for image classification
  - BLIP (Bootstrapping Language-Image Pre-training) for captioning
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Translation**: Google Translate API for multilingual support

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

#### Quick Start (Windows)
Simply double-click `start.bat` - it will automatically:
- Create a virtual environment (if needed)
- Install all dependencies
- Start the application

#### Manual Setup

1. **Clone or download this repository**

2. **Create a virtual environment (recommended)**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**:
   ```bash
   python app.py
   ```

6. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Usage

1. **Upload an Image**: Click or drag and drop an image into the upload area
2. **Add Information** (optional):
   - Enter the location of the issue
   - Add any additional notes
3. **Select Language**: Choose between Arabic or English interface
4. **Analyze**: Click the "Analyze Image" button
5. **View Results**: 
   - See the auto-generated caption
   - Review detected objects with confidence scores
   - View detailed analysis categorized by people, tools, and objects
   - Check metadata including location, notes, and timestamp

## Project Structure

```
PowerBI/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── style.css         # Stylesheet
│   └── script.js         # Frontend JavaScript
└── uploads/              # Uploaded images (created automatically)
```

## Model Information

The application uses pre-trained models from Hugging Face by default, but can also use a custom-trained model:

### Default Models:
- **Classification Model**: `google/vit-base-patch16-224`
  - Vision Transformer for object classification
  - Supports 1000+ object categories

- **Captioning Model**: `Salesforce/blip-image-captioning-base`
  - Generates natural language descriptions
  - Supports multilingual translation

### Custom Training:
You can train a custom trash classification model on the Kaggle dataset:
- **Dataset**: [Trash Type Image Dataset](https://www.kaggle.com/datasets/farzadnekouei/trash-type-image-dataset)
- **Training Script**: `train_trash_model.py`
- **Guide**: See `TRAINING_GUIDE.md` for detailed instructions

To use a custom trained model:
1. Train the model: `python train_trash_model.py`
2. Update `app.py`: Set `CUSTOM_MODEL_PATH = "models/trash_classifier"`
3. Restart the app

## API Endpoints

- `GET /`: Main application page
- `POST /api/analyze`: Analyze uploaded image
  - Parameters:
    - `image`: Image file (multipart/form-data)
    - `location`: Location string (optional)
    - `notes`: Additional notes (optional)
    - `language`: Language code ('en', 'ar', 'ar-eg')
  - Returns: JSON with classification results, caption, and analysis
- `GET /api/health`: Health check endpoint

## Notes

- First run may take longer as AI models are downloaded from Hugging Face
- Models are cached locally after first download
- Maximum file size: 16MB
- Supported formats: PNG, JPG, JPEG, GIF, WEBP

## Troubleshooting

### Models not loading
- Ensure you have a stable internet connection for first-time model download
- Check that you have sufficient disk space (models are ~500MB each)
- Verify PyTorch installation: `python -c "import torch; print(torch.__version__)"`

### Translation errors
- Google Translate API may have rate limits
- If translation fails, English captions will be displayed

### Port already in use
- Change the port in `app.py`: `app.run(debug=True, host='0.0.0.0', port=5001)`

## License

This project is provided as-is for educational and development purposes.

## Support

For issues or questions, please check the code comments or refer to the Flask and Transformers documentation.

