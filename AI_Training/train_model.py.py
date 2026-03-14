from ultralytics import YOLO
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import os

# 1️⃣ إخفاء نافذة tkinter الرئيسية
Tk().withdraw()

# 2️⃣ اختيار الصورة
image_path = askopenfilename(title="اختر صورة للعمل عليها")

# 3️⃣ التأكد إن الصورة اتاخدت صح
if not image_path:
    print("مفيش صورة مختارة! شغّل الكود تاني واختر صورة.")
    exit()

# 4️⃣ تحميل موديل YOLOv8
model = YOLO("yolov8n.pt")  # ممكن تغير لـs, m, l, x حسب الحاجة

# 5️⃣ عمل inference على الصورة
results = model(image_path)  # بيرجع list

# 6️⃣ عرض النتيجة (اخدنا العنصر الأول من القائمة)
results[0].show()

# 7️⃣ حفظ النتيجة في فولدر output_results
output_folder = "output_results"
os.makedirs(output_folder, exist_ok=True)
results[0].save(output_folder)

# 8️⃣ طباعة تفاصيل الـdetections
for r in results:
    print("Bounding Boxes (x1, y1, x2, y2):", r.boxes.xyxy)
    print("Confidence Scores:", r.boxes.conf)
    print("Class IDs:", r.boxes.cls)

print(f"✅ النتايج اتحفظت في الفولدر: {output_folder}")
