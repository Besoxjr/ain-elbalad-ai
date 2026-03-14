# Training Guide: Trash Classification Model

This guide explains how to train a custom trash classification model using the Kaggle dataset.

## Dataset

**Kaggle Dataset**: [Trash Type Image Dataset](https://www.kaggle.com/datasets/farzadnekouei/trash-type-image-dataset)

## Prerequisites

1. **Install additional training dependencies**:
   ```bash
   pip install -r requirements_training.txt
   ```

2. **Kaggle API Setup** (for automatic download):
   - Go to https://www.kaggle.com/account
   - Create API token (download `kaggle.json`)
   - Place it in `~/.kaggle/kaggle.json` (Linux/Mac) or `C:\Users\<username>\.kaggle\kaggle.json` (Windows)
   - Or manually download the dataset and extract to `trash_dataset/` folder

## Training Steps

### Option 1: Automatic Download and Training

1. **Set up Kaggle API** (see Prerequisites)

2. **Run training script**:
   ```bash
   python train_trash_model.py
   ```

   The script will:
   - Download the dataset from Kaggle
   - Load and preprocess images
   - Split into train/validation/test sets
   - Train a Vision Transformer (ViT) model
   - Save the trained model to `models/trash_classifier/`

### Option 2: Manual Dataset Download

1. **Download dataset manually**:
   - Go to https://www.kaggle.com/datasets/farzadnekouei/trash-type-image-dataset
   - Click "Download" button
   - Extract the zip file to `trash_dataset/` folder

2. **Run training script**:
   ```bash
   python train_trash_model.py
   ```

## Expected Dataset Structure

```
trash_dataset/
├── class1/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ...
├── class2/
│   ├── image1.jpg
│   └── ...
└── ...
```

## Training Configuration

You can modify these parameters in `train_trash_model.py`:

- `BATCH_SIZE = 16` - Batch size for training
- `LEARNING_RATE = 2e-5` - Learning rate
- `NUM_EPOCHS = 10` - Number of training epochs
- `IMAGE_SIZE = 224` - Input image size

## Using the Trained Model

After training completes:

1. **Update app.py**:
   ```python
   CUSTOM_MODEL_PATH = "models/trash_classifier"
   ```

2. **Restart the Flask app**:
   ```bash
   python app.py
   ```

The app will automatically load your custom trained model instead of the pre-trained one.

## Model Output

The trained model will be saved to:
- `models/trash_classifier/model files` - Model weights and config
- `models/trash_classifier/label_mappings.json` - Class label mappings

## Training Time

- Training time depends on:
  - Dataset size
  - Number of epochs
  - GPU availability (will use GPU if available, otherwise CPU)
  - Typically 1-3 hours on GPU, 5-10 hours on CPU

## Troubleshooting

1. **Out of Memory Error**:
   - Reduce `BATCH_SIZE` in `train_trash_model.py`
   - Use smaller image size

2. **Dataset Not Found**:
   - Ensure dataset is in `trash_dataset/` folder
   - Check folder structure matches expected format

3. **Kaggle API Error**:
   - Verify `kaggle.json` is in correct location
   - Check API token is valid
   - Or download dataset manually

## Notes

- The model is fine-tuned from `google/vit-base-patch16-224`
- Training uses validation set for early stopping
- Best model checkpoint is saved automatically
- Model will be optimized for trash/waste classification

