# train_trash_model.py

import os
import zipfile
from pathlib import Path
from sklearn.model_selection import train_test_split
from tqdm import tqdm

import torch
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from PIL import Image

from transformers import ViTForImageClassification, ViTFeatureExtractor, TrainingArguments, Trainer

# ---------------------------
# 1. إعداد المسارات والداتا
# ---------------------------
DATA_DIR = Path("trash_dataset")  # مكان الداتا بعد تحميلها
MODEL_DIR = Path("models/trash_classifier")
MODEL_DIR.mkdir(parents=True, exist_ok=True)

# لو عندك zip من Kaggle، فك الضغط
if (DATA_DIR / "trash-type-image-dataset").exists() == False:
    with zipfile.ZipFile("trash-type-image-dataset.zip", "r") as zip_ref:
        zip_ref.extractall(DATA_DIR)

# ---------------------------
# 2. تجهيز dataset class
# ---------------------------
class TrashDataset(Dataset):
    def __init__(self, image_paths, labels, feature_extractor):
        self.image_paths = image_paths
        self.labels = labels
        self.feature_extractor = feature_extractor

    def __len__(self):
        return len(self.image_paths)

    def __getitem__(self, idx):
        image = Image.open(self.image_paths[idx]).convert("RGB")
        encoding = self.feature_extractor(images=image, return_tensors="pt")
        item = {k: v.squeeze() for k, v in encoding.items()}
        item["labels"] = torch.tensor(self.labels[idx])
        return item

# ---------------------------
# 3. تحميل الصور والـ labels
# ---------------------------
image_paths = []
image_labels = []
class_names = sorted([d.name for d in (DATA_DIR/"trash-type-image-dataset").iterdir() if d.is_dir()])
class_to_idx = {c: i for i, c in enumerate(class_names)}

for class_name in class_names:
    class_folder = DATA_DIR / "trash-type-image-dataset" / class_name
    for img_file in class_folder.iterdir():
        if img_file.suffix.lower() in [".jpg", ".jpeg", ".png"]:
            image_paths.append(img_file)
            image_labels.append(class_to_idx[class_name])

# تقسيم train/val/test
train_paths, test_paths, train_labels, test_labels = train_test_split(
    image_paths, image_labels, test_size=0.2, stratify=image_labels, random_state=42
)
train_paths, val_paths, train_labels, val_labels = train_test_split(
    train_paths, train_labels, test_size=0.1, stratify=train_labels, random_state=42
)

# ---------------------------
# 4. Feature extractor (ViT)
# ---------------------------
feature_extractor = ViTFeatureExtractor.from_pretrained("google/vit-base-patch16-224-in21k")

train_dataset = TrashDataset(train_paths, train_labels, feature_extractor)
val_dataset = TrashDataset(val_paths, val_labels, feature_extractor)
test_dataset = TrashDataset(test_paths, test_labels, feature_extractor)

# ---------------------------
# 5. إعداد الموديل
# ---------------------------
model = ViTForImageClassification.from_pretrained(
    "google/vit-base-patch16-224-in21k",
    num_labels=len(class_names),
    id2label={i:c for i,c in enumerate(class_names)},
    label2id={c:i for i,c in enumerate(class_names)}
)

# ---------------------------
# 6. Training setup
# ---------------------------
training_args = TrainingArguments(
    output_dir=str(MODEL_DIR),
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    evaluation_strategy="epoch",
    save_strategy="epoch",
    num_train_epochs=5,
    learning_rate=2e-5,
    logging_dir="logs",
    load_best_model_at_end=True,
    metric_for_best_model="accuracy"
)

# ---------------------------
# 7. Metrics
# ---------------------------
import numpy as np
from sklearn.metrics import accuracy_score

def compute_metrics(p):
    preds = np.argmax(p.predictions, axis=1)
    return {"accuracy": accuracy_score(p.label_ids, preds)}

# ---------------------------
# 8. Trainer
# ---------------------------
trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset,
    compute_metrics=compute_metrics
)

# ---------------------------
# 9. Training
# ---------------------------
trainer.train()

# ---------------------------
# 10. حفظ الموديل
# ---------------------------
model.save_pretrained(MODEL_DIR)
feature_extractor.save_pretrained(MODEL_DIR)
print("Training done! Model saved to", MODEL_DIR)
