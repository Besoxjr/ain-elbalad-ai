# دليل تدريب النموذج على صور من سطح المكتب
# Training Guide: Custom Images from Desktop

## 📋 المتطلبات / Requirements

- Python 3.8 أو أحدث
- صور منظمة في مجلدات على سطح المكتب

## 📁 تنظيم الصور / Organize Images

### الطريقة الأولى / Method 1: مجلد training_images

أنشئ مجلد `training_images` على سطح المكتب وضَع فيه المجلدات حسب الفئات:

```
Desktop/
└── training_images/
    ├── class1/
    │   ├── image1.jpg
    │   ├── image2.jpg
    │   └── ...
    ├── class2/
    │   ├── image1.jpg
    │   └── ...
    └── class3/
        ├── image1.jpg
        └── ...
```

### الطريقة الثانية / Method 2: مجلدات مباشرة على سطح المكتب

أنشئ مجلدات مباشرة على سطح المكتب:

```
Desktop/
├── class1/
│   ├── image1.jpg
│   └── ...
├── class2/
│   ├── image1.jpg
│   └── ...
└── class3/
    ├── image1.jpg
    └── ...
```

## 🚀 التشغيل / Running

### Windows:
1. انقر نقراً مزدوجاً على `train_custom.bat`
2. أو شغّل من سطر الأوامر:
   ```bash
   train_custom.bat
   ```

### يدوياً / Manually:
```bash
python train_custom_model.py
```

## ⚙️ الإعدادات / Configuration

يمكنك تعديل الإعدادات في `train_custom_model.py`:

```python
BATCH_SIZE = 8          # حجم الدفعة
LEARNING_RATE = 2e-5    # معدل التعلم
NUM_EPOCHS = 5          # عدد الدورات التدريبية
```

## 📊 النتيجة / Result

بعد التدريب، سيتم حفظ النموذج في:
```
models/trash_classifier/
```

النموذج سيعمل تلقائياً في `app.py` عند إعادة التشغيل.

## 💡 نصائح / Tips

1. **عدد الصور**: يُفضل 50+ صورة لكل فئة للحصول على نتائج أفضل
2. **جودة الصور**: استخدم صور واضحة ومتنوعة
3. **التنوع**: أضف صور من زوايا وظروف إضاءة مختلفة
4. **التوازن**: حاول أن يكون عدد الصور متساوياً تقريباً لكل فئة

## 🔍 أمثلة على الفئات / Example Classes

يمكنك استخدام فئات مثل:
- `fire` / `حريق`
- `trash` / `قمامة`
- `accident` / `حادث`
- `damage` / `كسر`
- `traffic` / `زحمة`

أو أي فئات أخرى تريدها!

