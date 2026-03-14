"""
Training script for trash classification model using Kaggle dataset
Dataset: https://www.kaggle.com/datasets/farzadnekouei/trash-type-image-dataset
"""

import os
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from PIL import Image
import json
from transformers import ViTForImageClassification, ViTImageProcessor, TrainingArguments, Trainer
from transformers import AutoImageProcessor, AutoModelForImageClassification
from sklearn.model_selection import train_test_split
import logging
from tqdm import tqdm
import shutil

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
DATASET_PATH = "trash_dataset"
MODEL_SAVE_PATH = "models/trash_classifier"
BATCH_SIZE = 16
LEARNING_RATE = 2e-5
NUM_EPOCHS = 10
IMAGE_SIZE = 224

class TrashDataset(Dataset):
    """Custom dataset for trash classification"""
    def __init__(self, image_paths, labels, processor, transform=None):
        self.image_paths = image_paths
        self.labels = labels
        self.processor = processor
        self.transform = transform
    
    def __len__(self):
        return len(self.image_paths)
    
    def __getitem__(self, idx):
        image_path = self.image_paths[idx]
        label = self.labels[idx]
        
        # Load image
        try:
            image = Image.open(image_path).convert('RGB')
            
            # Apply transforms if provided
            if self.transform:
                image = self.transform(image)
            
            # Process with ViT processor
            encoding = self.processor(image, return_tensors="pt")
            pixel_values = encoding['pixel_values'].squeeze(0)
            
            return {
                'pixel_values': pixel_values,
                'labels': torch.tensor(label, dtype=torch.long)
            }
        except Exception as e:
            logger.error(f"Error loading image {image_path}: {str(e)}")
            # Return a dummy image
            dummy_image = Image.new('RGB', (224, 224), color='black')
            encoding = self.processor(dummy_image, return_tensors="pt")
            pixel_values = encoding['pixel_values'].squeeze(0)
            return {
                'pixel_values': pixel_values,
                'labels': torch.tensor(0, dtype=torch.long)
            }

def download_kaggle_dataset(dataset_name="farzadnekouei/trash-type-image-dataset"):
    """
    Download dataset from Kaggle
    Requires kaggle API credentials in ~/.kaggle/kaggle.json
    """
    try:
        import kaggle
        logger.info(f"Downloading dataset: {dataset_name}")
        
        # Create dataset directory
        os.makedirs(DATASET_PATH, exist_ok=True)
        
        # Download dataset
        kaggle.api.dataset_download_files(dataset_name, path=DATASET_PATH, unzip=True)
        logger.info("Dataset downloaded successfully!")
        return True
    except ImportError:
        logger.error("Kaggle API not installed. Install with: pip install kaggle")
        logger.info("Alternatively, manually download the dataset and extract to 'trash_dataset' folder")
        return False
    except Exception as e:
        logger.error(f"Error downloading dataset: {str(e)}")
        logger.info("Please download the dataset manually from Kaggle and extract to 'trash_dataset' folder")
        return False

def load_dataset_from_folder(dataset_path):
    """
    Load dataset from folder structure
    Expected structure:
    trash_dataset/
        class1/
            image1.jpg
            image2.jpg
        class2/
            image1.jpg
            ...
    Or:
    trash_dataset/
        trash-type-image-dataset/
            class1/
            class2/
    """
    image_paths = []
    labels = []
    label_to_id = {}
    id_to_label = {}
    
    if not os.path.exists(dataset_path):
        logger.error(f"Dataset path not found: {dataset_path}")
        return None, None, None, None
    
    # Check if there's a subdirectory (common with Kaggle downloads)
    subdirs = [d for d in os.listdir(dataset_path) if os.path.isdir(os.path.join(dataset_path, d))]
    if len(subdirs) == 1 and not any(os.path.isfile(os.path.join(dataset_path, f)) for f in os.listdir(dataset_path)):
        # Likely the dataset is in a subdirectory
        dataset_path = os.path.join(dataset_path, subdirs[0])
        logger.info(f"Using subdirectory: {dataset_path}")
    
    # Get all class folders (directories that contain images)
    class_folders = []
    for item in os.listdir(dataset_path):
        item_path = os.path.join(dataset_path, item)
        if os.path.isdir(item_path):
            # Check if directory contains image files
            has_images = False
            for ext in ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']:
                if any(f.endswith(ext) for f in os.listdir(item_path)):
                    has_images = True
                    break
            if has_images:
                class_folders.append(item)
    
    if not class_folders:
        logger.error(f"No class folders with images found in {dataset_path}")
        return None, None, None, None
    
    class_folders.sort()
    
    # Create label mappings
    for idx, class_name in enumerate(class_folders):
        label_to_id[class_name] = idx
        id_to_label[idx] = class_name
    
    logger.info(f"Found {len(class_folders)} classes: {class_folders}")
    
    # Load images
    import glob
    for class_name in class_folders:
        class_path = os.path.join(dataset_path, class_name)
        label_id = label_to_id[class_name]
        
        # Get all image files
        image_files = []
        for ext in ['*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG']:
            image_files.extend(glob.glob(os.path.join(class_path, '**', ext), recursive=True))
            image_files.extend(glob.glob(os.path.join(class_path, ext)))
        
        # Remove duplicates
        image_files = list(set(image_files))
        
        logger.info(f"Class '{class_name}': {len(image_files)} images")
        
        for img_path in image_files:
            image_paths.append(img_path)
            labels.append(label_id)
    
    logger.info(f"Total images loaded: {len(image_paths)}")
    return image_paths, labels, label_to_id, id_to_label

def prepare_datasets(image_paths, labels, test_size=0.2, val_size=0.1):
    """Split dataset into train, validation, and test sets"""
    # First split: train + val vs test
    train_val_paths, test_paths, train_val_labels, test_labels = train_test_split(
        image_paths, labels, test_size=test_size, stratify=labels, random_state=42
    )
    
    # Second split: train vs val
    train_paths, val_paths, train_labels, val_labels = train_test_split(
        train_val_paths, train_val_labels, test_size=val_size/(1-test_size), 
        stratify=train_val_labels, random_state=42
    )
    
    logger.info(f"Train: {len(train_paths)}, Val: {len(val_paths)}, Test: {len(test_paths)}")
    return train_paths, val_paths, test_paths, train_labels, val_labels, test_labels

def train_model(train_paths, train_labels, val_paths, val_labels, label_to_id, id_to_label):
    """Train the trash classification model"""
    
    # Load base model
    model_name = "google/vit-base-patch16-224"
    logger.info(f"Loading base model: {model_name}")
    
    processor = ViTImageProcessor.from_pretrained(model_name)
    
    # Load model and update for custom number of classes
    num_labels = len(label_to_id)
    model = ViTForImageClassification.from_pretrained(
        model_name,
        num_labels=num_labels,
        ignore_mismatched_sizes=True
    )
    
    # Update model config
    model.config.id2label = id_to_label
    model.config.label2id = label_to_id
    
    # Data transforms
    transform = transforms.Compose([
        transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
        transforms.ToTensor(),
    ])
    
    # Create datasets
    train_dataset = TrashDataset(train_paths, train_labels, processor, transform)
    val_dataset = TrashDataset(val_paths, val_labels, processor, transform)
    
    # Training arguments
    training_args = TrainingArguments(
        output_dir='./training_output',
        num_train_epochs=NUM_EPOCHS,
        per_device_train_batch_size=BATCH_SIZE,
        per_device_eval_batch_size=BATCH_SIZE,
        learning_rate=LEARNING_RATE,
        weight_decay=0.01,
        logging_dir='./logs',
        logging_steps=50,
        eval_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
        metric_for_best_model="accuracy",
        save_total_limit=3,
        push_to_hub=False,
    )
    
    # Custom compute_metrics function
    def compute_metrics(eval_pred):
        predictions, labels = eval_pred
        predictions = predictions.argmax(axis=-1)
        accuracy = (predictions == labels).mean()
        return {"accuracy": accuracy}
    
    # Create trainer
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset,
        compute_metrics=compute_metrics,
    )
    
    # Train
    logger.info("Starting training...")
    trainer.train()
    
    # Save model
    os.makedirs(MODEL_SAVE_PATH, exist_ok=True)
    model.save_pretrained(MODEL_SAVE_PATH)
    processor.save_pretrained(MODEL_SAVE_PATH)
    
    # Save label mappings
    with open(os.path.join(MODEL_SAVE_PATH, 'label_mappings.json'), 'w', encoding='utf-8') as f:
        json.dump({
            'label_to_id': label_to_id,
            'id_to_label': id_to_label
        }, f, indent=2, ensure_ascii=False)
    
    logger.info(f"Model saved to {MODEL_SAVE_PATH}")
    return model, processor

def main():
    """Main training function"""
    logger.info("=== Trash Classification Model Training ===")
    
    # Step 1: Download dataset (or use existing)
    dataset_path = os.path.join(DATASET_PATH, "trash-type-image-dataset")
    if not os.path.exists(dataset_path):
        # Try alternative paths
        if os.path.exists(DATASET_PATH):
            # Check if dataset is directly in DATASET_PATH
            subdirs = [d for d in os.listdir(DATASET_PATH) if os.path.isdir(os.path.join(DATASET_PATH, d))]
            if subdirs:
                dataset_path = DATASET_PATH
            else:
                logger.info("Attempting to download dataset from Kaggle...")
                if not download_kaggle_dataset():
                    logger.error("Please download the dataset manually and extract to 'trash_dataset' folder")
                    return
                dataset_path = os.path.join(DATASET_PATH, "trash-type-image-dataset")
        else:
            logger.info("Attempting to download dataset from Kaggle...")
            if not download_kaggle_dataset():
                logger.error("Please download the dataset manually and extract to 'trash_dataset' folder")
                return
            dataset_path = os.path.join(DATASET_PATH, "trash-type-image-dataset")
    
    # Step 2: Load dataset
    logger.info("Loading dataset...")
    image_paths, labels, label_to_id, id_to_label = load_dataset_from_folder(dataset_path)
    
    if image_paths is None or len(image_paths) == 0:
        logger.error("No images found in dataset!")
        return
    
    # Step 3: Prepare datasets
    logger.info("Preparing train/val/test splits...")
    train_paths, val_paths, test_paths, train_labels, val_labels, test_labels = prepare_datasets(
        image_paths, labels
    )
    
    # Step 4: Train model
    logger.info("Training model...")
    model, processor = train_model(
        train_paths, train_labels, 
        val_paths, val_labels,
        label_to_id, id_to_label
    )
    
    logger.info("Training completed successfully!")
    logger.info(f"Model saved to: {MODEL_SAVE_PATH}")
    logger.info("You can now use this model in app.py by setting:")
    logger.info(f"  MODEL_PATH = '{MODEL_SAVE_PATH}'")

if __name__ == '__main__':
    main()

