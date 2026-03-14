"""
Training script for custom image classification model using images from Desktop
This script allows you to train a model on your own images organized in folders
"""

import os
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from PIL import Image
import json
import shutil
from transformers import ViTForImageClassification, ViTImageProcessor, TrainingArguments, Trainer
from transformers import AutoImageProcessor, AutoModelForImageClassification
from sklearn.model_selection import train_test_split
import logging
from tqdm import tqdm
import glob

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
DESKTOP_PATH = os.path.join(os.path.expanduser("~"), "Desktop")  # Path to Desktop
CUSTOM_DATASET_PATH = "custom_dataset"  # Where to copy images from Desktop
MODEL_SAVE_PATH = "models/trash_classifier"
BATCH_SIZE = 8  # Reduced for smaller datasets
LEARNING_RATE = 2e-5
NUM_EPOCHS = 5  # Reduced for faster training
IMAGE_SIZE = 224

class CustomImageDataset(Dataset):
    """Custom dataset for image classification"""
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

def organize_images_from_desktop():
    """
    Organize images from Desktop into class folders
    Expected structure on Desktop:
    Desktop/
        training_images/
            class1/
                image1.jpg
                image2.jpg
            class2/
                image1.jpg
                ...
    Or just folders directly on Desktop:
    Desktop/
        class1/
            image1.jpg
        class2/
            image1.jpg
    """
    logger.info("Looking for images on Desktop...")
    
    # Check for training_images folder first
    training_folder = os.path.join(DESKTOP_PATH, "training_images")
    if os.path.exists(training_folder):
        logger.info(f"Found 'training_images' folder on Desktop")
        return training_folder
    
    # Check if Desktop has class folders directly
    desktop_items = os.listdir(DESKTOP_PATH)
    class_folders = []
    
    for item in desktop_items:
        item_path = os.path.join(DESKTOP_PATH, item)
        if os.path.isdir(item_path):
            # Check if directory contains image files
            has_images = False
            for ext in ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG', '.bmp', '.BMP']:
                if any(f.endswith(ext) for f in os.listdir(item_path)):
                    has_images = True
                    break
            if has_images:
                class_folders.append(item)
    
    if class_folders:
        logger.info(f"Found {len(class_folders)} class folders on Desktop: {class_folders}")
        # Create a temporary folder structure
        temp_folder = os.path.join(DESKTOP_PATH, "training_images_temp")
        os.makedirs(temp_folder, exist_ok=True)
        
        for class_name in class_folders:
            class_path = os.path.join(DESKTOP_PATH, class_name)
            dest_path = os.path.join(temp_folder, class_name)
            shutil.copytree(class_path, dest_path, dirs_exist_ok=True)
            logger.info(f"Copied {class_name} to temporary folder")
        
        return temp_folder
    
    logger.error("No class folders found on Desktop!")
    logger.info("Please organize your images in folders like this:")
    logger.info("  Desktop/training_images/class1/image1.jpg")
    logger.info("  Desktop/training_images/class2/image1.jpg")
    logger.info("Or create folders directly on Desktop:")
    logger.info("  Desktop/class1/image1.jpg")
    logger.info("  Desktop/class2/image1.jpg")
    return None

def copy_dataset_to_project(source_path):
    """Copy dataset from Desktop to project folder"""
    if not source_path or not os.path.exists(source_path):
        return False
    
    # Create custom dataset folder
    if os.path.exists(CUSTOM_DATASET_PATH):
        logger.info(f"Removing existing {CUSTOM_DATASET_PATH}...")
        shutil.rmtree(CUSTOM_DATASET_PATH)
    
    logger.info(f"Copying dataset from {source_path} to {CUSTOM_DATASET_PATH}...")
    shutil.copytree(source_path, CUSTOM_DATASET_PATH)
    logger.info("Dataset copied successfully!")
    return True

def load_dataset_from_folder(dataset_path):
    """
    Load dataset from folder structure
    Expected structure:
    dataset_path/
        class1/
            image1.jpg
            image2.jpg
        class2/
            image1.jpg
            ...
    """
    image_paths = []
    labels = []
    label_to_id = {}
    id_to_label = {}
    
    if not os.path.exists(dataset_path):
        logger.error(f"Dataset path not found: {dataset_path}")
        return None, None, None, None
    
    # Get all class folders (directories that contain images)
    class_folders = []
    for item in os.listdir(dataset_path):
        item_path = os.path.join(dataset_path, item)
        if os.path.isdir(item_path):
            # Check if directory contains image files
            has_images = False
            for ext in ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG', '.bmp', '.BMP']:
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
    for class_name in class_folders:
        class_path = os.path.join(dataset_path, class_name)
        label_id = label_to_id[class_name]
        
        # Get all image files
        image_files = []
        for ext in ['*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG', '*.bmp', '*.BMP']:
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
    if len(image_paths) < 10:
        logger.warning("Very small dataset! Using all data for training.")
        return image_paths, [], [], labels, [], []
    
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
    """Train the custom image classification model"""
    logger.info("Initializing model...")
    
    # Load pre-trained ViT model
    model_name = "google/vit-base-patch16-224"
    processor = ViTImageProcessor.from_pretrained(model_name)
    
    # Create model with custom number of labels
    num_labels = len(label_to_id)
    model = ViTForImageClassification.from_pretrained(
        model_name,
        num_labels=num_labels,
        ignore_mismatched_sizes=True
    )
    
    logger.info(f"Model initialized with {num_labels} classes")
    
    # Create datasets
    train_dataset = CustomImageDataset(train_paths, train_labels, processor)
    val_dataset = CustomImageDataset(val_paths, val_labels, processor) if val_paths else None
    
    # Create data loaders
    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=BATCH_SIZE, shuffle=False) if val_dataset else None
    
    # Training setup
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    logger.info(f"Using device: {device}")
    
    optimizer = torch.optim.AdamW(model.parameters(), lr=LEARNING_RATE)
    criterion = nn.CrossEntropyLoss()
    
    # Training loop
    logger.info("Starting training...")
    best_val_loss = float('inf')
    
    for epoch in range(NUM_EPOCHS):
        # Training phase
        model.train()
        train_loss = 0
        train_correct = 0
        train_total = 0
        
        progress_bar = tqdm(train_loader, desc=f"Epoch {epoch+1}/{NUM_EPOCHS} [Train]")
        for batch in progress_bar:
            pixel_values = batch['pixel_values'].to(device)
            labels = batch['labels'].to(device)
            
            optimizer.zero_grad()
            outputs = model(pixel_values=pixel_values, labels=labels)
            loss = outputs.loss
            loss.backward()
            optimizer.step()
            
            train_loss += loss.item()
            predictions = outputs.logits.argmax(dim=1)
            train_correct += (predictions == labels).sum().item()
            train_total += labels.size(0)
            
            progress_bar.set_postfix({
                'loss': f'{loss.item():.4f}',
                'acc': f'{100*train_correct/train_total:.2f}%'
            })
        
        avg_train_loss = train_loss / len(train_loader)
        train_acc = 100 * train_correct / train_total
        
        # Validation phase
        if val_loader:
            model.eval()
            val_loss = 0
            val_correct = 0
            val_total = 0
            
            with torch.no_grad():
                for batch in tqdm(val_loader, desc=f"Epoch {epoch+1}/{NUM_EPOCHS} [Val]"):
                    pixel_values = batch['pixel_values'].to(device)
                    labels = batch['labels'].to(device)
                    
                    outputs = model(pixel_values=pixel_values, labels=labels)
                    loss = outputs.loss
                    
                    val_loss += loss.item()
                    predictions = outputs.logits.argmax(dim=1)
                    val_correct += (predictions == labels).sum().item()
                    val_total += labels.size(0)
            
            avg_val_loss = val_loss / len(val_loader)
            val_acc = 100 * val_correct / val_total
            
            logger.info(f"Epoch {epoch+1}/{NUM_EPOCHS}:")
            logger.info(f"  Train Loss: {avg_train_loss:.4f}, Train Acc: {train_acc:.2f}%")
            logger.info(f"  Val Loss: {avg_val_loss:.4f}, Val Acc: {val_acc:.2f}%")
            
            # Save best model
            if avg_val_loss < best_val_loss:
                best_val_loss = avg_val_loss
                logger.info("  -> New best model! Saving...")
        else:
            logger.info(f"Epoch {epoch+1}/{NUM_EPOCHS}:")
            logger.info(f"  Train Loss: {avg_train_loss:.4f}, Train Acc: {train_acc:.2f}%")
    
    # Save final model
    logger.info("Saving model...")
    os.makedirs(MODEL_SAVE_PATH, exist_ok=True)
    
    model.save_pretrained(MODEL_SAVE_PATH)
    processor.save_pretrained(MODEL_SAVE_PATH)
    
    # Save label mappings
    label_mappings = {
        'id_to_label': id_to_label,
        'label_to_id': label_to_id
    }
    
    with open(os.path.join(MODEL_SAVE_PATH, 'label_mappings.json'), 'w', encoding='utf-8') as f:
        json.dump(label_mappings, f, ensure_ascii=False, indent=2)
    
    logger.info(f"Model saved to {MODEL_SAVE_PATH}")
    logger.info(f"Classes: {list(label_to_id.keys())}")
    
    return model, processor

def main():
    """Main training function"""
    logger.info("=" * 60)
    logger.info("Custom Model Training from Desktop Images")
    logger.info("=" * 60)
    
    # Step 1: Find images on Desktop
    source_path = organize_images_from_desktop()
    if not source_path:
        logger.error("Could not find images on Desktop. Please organize your images first.")
        return
    
    # Step 2: Copy to project folder
    if not copy_dataset_to_project(source_path):
        logger.error("Failed to copy dataset")
        return
    
    # Step 3: Load dataset
    logger.info("Loading dataset...")
    image_paths, labels, label_to_id, id_to_label = load_dataset_from_folder(CUSTOM_DATASET_PATH)
    
    if not image_paths:
        logger.error("No images found in dataset!")
        return
    
    # Step 4: Prepare datasets
    logger.info("Preparing datasets...")
    train_paths, val_paths, test_paths, train_labels, val_labels, test_labels = prepare_datasets(
        image_paths, labels
    )
    
    # Step 5: Train model
    logger.info("Starting training process...")
    model, processor = train_model(
        train_paths, train_labels, val_paths, val_labels, label_to_id, id_to_label
    )
    
    logger.info("=" * 60)
    logger.info("Training completed successfully!")
    logger.info(f"Model saved to: {MODEL_SAVE_PATH}")
    logger.info("You can now use this model in app.py")
    logger.info("=" * 60)

if __name__ == "__main__":
    main()

