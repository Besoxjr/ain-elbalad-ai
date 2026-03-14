from flask import Flask, render_template, request, jsonify, send_from_directory
# Note: flask_sqlalchemy and sqlalchemy are installed via: pip install -r requirements.txt
# Linter warnings will resolve once the IDE recognizes the installed packages
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import desc
import os
import json
import requests
from datetime import datetime
from werkzeug.utils import secure_filename
import torch
from PIL import Image
import io
import base64
# Note: transformers package must be installed via: pip install -r requirements.txt
# Linter warnings will resolve once the package is installed
from transformers import BlipProcessor, BlipForConditionalGeneration, AutoImageProcessor, AutoModelForImageClassification, AutoTokenizer, AutoModelForSequenceClassification, pipeline
import torchvision.transforms as transforms
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try to import translator
try:
    from googletrans import Translator
    translator = Translator()
except ImportError:
    logger.warning("googletrans not available, translations will be limited")
    translator = None

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Database configuration - use absolute path
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(basedir, "reports.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('static', exist_ok=True)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Database Model
class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    image_data = db.Column(db.Text, nullable=True)  # Base64 encoded image (optional)
    classifications = db.Column(db.Text, nullable=True)  # JSON string (optional)
    caption = db.Column(db.Text, nullable=True)  # Optional if no image
    analysis_summary = db.Column(db.Text, nullable=True)  # Optional if no image
    location = db.Column(db.String(500))
    latitude = db.Column(db.Float)  # GPS latitude
    longitude = db.Column(db.Float)  # GPS longitude
    notes = db.Column(db.Text)
    department = db.Column(db.String(100))  # Display name from CATEGORY_NAMES
    suggested_department = db.Column(db.String(100))  # AI-suggested department
    suggestion_confidence = db.Column(db.Integer)  # Confidence score 0-100
    matched_keywords = db.Column(db.Text)  # JSON string of matched keywords
    status = db.Column(db.String(50), default='pending')  # pending, reviewed, resolved, archived
    language = db.Column(db.String(10), default='en')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'image': self.image_data,
            'classifications': self._parse_json_field(self.classifications, []),
            'caption': self.caption,
            'analysis_summary': self.analysis_summary,
            'location': self.location,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'notes': self.notes,
            'department': self.department,
            'suggested_department': self.suggested_department,
            'suggestion_confidence': self.suggestion_confidence,
            'matched_keywords': self._parse_matched_keywords(),
            'status': self.status,
            'language': self.language,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def _parse_json_field(self, field_value, default=None):
        """Safely parse JSON field"""
        if not field_value:
            return default if default is not None else []
        try:
            if isinstance(field_value, str):
                return json.loads(field_value)
            return field_value
        except (json.JSONDecodeError, TypeError):
            return default if default is not None else []
    
    def _parse_matched_keywords(self):
        """Safely parse matched_keywords JSON"""
        return self._parse_json_field(self.matched_keywords, [])

# Department Keywords System
# 11 categories required by supervisor - internal keys
DEPARTMENT_KEYWORDS = {
    'traffic': {
        'ar': ['حادث', 'سيارات', 'زحمة', 'مخالفة سير', 'حادث'],
        'ar-eg': ['حادثة', 'زحمة', 'عربيات واقفة غلط', 'طريق واقف', 'خبطه', 'دغطة', 'تصادم', 'عربية مقلوبة', 
'جرار معطل', 'اختناق مروري', 'زحمة', 'تكدس', 'ركنة غلط', 
'ركنة صف تاني', 'صف تالت', 'ركنة عكسي', 'مشي مخالف', 
'عكس اتجاه', 'مطبات كتير', 'اشارة بايظة', 'اشارة فاضية', 
'اشارة معطلة', 'عربية معطلة', 'كاوتش فرقع', 'كوتش نايم', 
'عربية واقفة نص الشارع', 'فرامل بايظة', 'مقطورة', 
'لودر واقف', 'موتوسيكل خابط', 'توك توك عامل مصيبة', 
'عربية ماشية غلط', 'سواق متهور', 'سواقة خطر', 'تفحيط', 
'فرملة مفاجئة', 'طريق مقفول', 'جرار زراعي', 'نقل تقيل'],
        'en': ['accident', 'traffic jam', 'wrong parking', 'collision', 'car', 'vehicle', 'road', 'parking', 'traffic']
    },
    'cleaning_environment': {
        'ar': ['قمامة', 'مخلفات', 'كيس زبالة', 'تلوث', 'زبالة', 'نفايات', 'نظافة', 'بيئة', 'هواء ملوث', 'ضوضاء', 'تلوث بيئي', 'نظافة عامة', 'بيئة نظيفة'],
        'ar-eg': ['زبالة', 'كراكيب', 'شارع وسخ', 'مخلفات', 'زبالة', 'قمامة', 'كيس زبالة', 'شوال زبالة', 'مخلفات', 
'مخلفات بناء', 'تراب', 'رمال', 'حشرات', 'ناموس', 'صراصير', 
'فيران', 'جرذان', 'ريحة وحشة', 'ريحة زبالة', 'كركبة', 
'شارع وسخ', 'تراكم قمامة', 'كومة زبالة', 
'أكل مرمي', 'بقايا أكل', 'بلاستيك مرمي', 
'كرتون مرمي', 'شنطة وسخة', 'تركم وساخة', 'مجاري', 
'صرف صحي', 'صرف بايظ', 'صرف مسدود', 'بالوعة مليانة', 
'بالوعة بايظة', 'زبالة مرمية', 'قمامة في الشارع', 
'مخلفات مطبخ', 'مخلفات مصانع', 'تراب كتير',
'نظافة', 'بيئة', 'تلوث', 'هواء ملوث', 'ضوضاء', 'تلوث بيئي', 'نظافة عامة', 'بيئة نظيفة',
'دخان عوادم', 'دخان مصانع', 'ضوضاء عالية', 'صوت عالي', 'تلوث الهواء', 'تلوث المياه', 'تلوث التربة', 'نفايات خطرة', 'مواد كيميائية', 'انبعاثات ضارة'
],
        'en': ['garbage', 'trash', 'waste', 'pollution', 'rubbish', 'litter', 'debris', 'dirty', 'cleanliness', 'environment', 'air pollution', 'noise', 'environmental pollution', 'public cleanliness', 'clean environment']
    },
    'roads': {
        'ar': ['حفرة', 'كسر', 'شارع مكسور', 'ماسورة مكسورة', 'رصيف مكسور', 'طريق تالف', 'مطبات', 'شقوق', 'كسر', 'تلف', 'تدمير'],
        'ar-eg': ['مطب', 'حفرة', 'طريق بايظ', 'رصيف مهدود', 'حفرة عميقة', 'طريق مكسور', 'رصيف مكسور', 'ماسورة مكسورة', 'كسر',
'مطب كبير', 'حفرة كبيرة', 'طريق متشقق', 'رصيف متكسر', 'مطبات كتير',
'طريق وعر', 'شارع متهالك', 'رصيف متهدم', 'ماسورة مكسورة', 'كابل مكشوف',
'حفرة في الشارع', 'طريق غير آمن', 'رصيف غير مستوي', 'مطبات خطيرة'
],
        'en': ['road damage', 'pothole', 'broken street', 'sidewalk damage', 'crack', 'hole', 'damage', 'broken', 'bump', 'uneven']
    },
    'fire_fighting': {
        'ar': ['حريق', 'دخان', 'نار', 'ماس كهربائي', 'حريق', 'نار', 'دخان', 'اشتعال'],
        'ar-eg': ['نار', 'دخان', 'حريقة', 'شرز كهربا', 'ولعة', 'لهب', 'شرر', 'شرار', 'حريق', 
'دخان', 'كتمة', 'كتمة دخان', 'ريحة حريق', 'ريحة ولعة', 
'ماس كهرباء', 'ماس كهربا', 'كابل مولع', 'سلك مولع', 
'انفجار', 'فرقعة', 'جارجر', 'صوت فرقعة', 
'تسريب غاز', 'غاز متسرب', 'سخان مولع', 
'بوتاجاز مولع', 'حريق كهربائي', 'موتور مولع', 
'لوحة كهرباء مولعة', 'شعلة كبيرة', 'دخان اسود'
],
        'en': ['fire', 'smoke', 'flames', 'electrical short', 'burning', 'blaze', 'flame']
    },
    'electricity': {
        'ar': ['كهرباء', 'انقطاع كهرباء', 'انقطاع التيار', 'ماس كهربائي', 'عمود كهرباء', 'كابل كهرباء', 'سلك كهرباء', 'لوحة كهرباء', 'مصباح معطل', 'إنارة معطلة'],
        'ar-eg': ['كهربا', 'كهرباء', 'انقطاع كهربا', 'انقطاع كهرباء', 'انقطاع التيار', 'ماس كهربا', 'ماس كهرباء', 
'عمود كهربا', 'عمود كهرباء', 'كابل كهربا', 'كابل كهرباء', 'سلك كهربا', 'سلك كهرباء', 
'لوحة كهربا', 'لوحة كهرباء', 'مصباح بايظ', 'مصباح معطل', 'إنارة بايظة', 'إنارة معطلة', 
'لمبة مطفية', 'لمبة بايظة', 'فيوز فرقع', 'فيوز محترق', 'كابل مقطوع', 'سلك مقطوع', 
'عمود مائل', 'عمود مكسور', 'كابل مكشوف', 'سلك مكشوف', 'خطر كهرباء', 'صعقة كهربائية'
],
        'en': ['electricity', 'power outage', 'blackout', 'electrical short', 'power pole', 'electric cable', 'electrical wire', 'electrical panel', 'broken light', 'street light']
    },
    'water': {
        'ar': ['مياه', 'انقطاع مياه', 'ماسورة مكسورة', 'تسريب مياه', 'مياه مقطوعة', 'مياه غير صالحة', 'مياه ملوثة', 'مياه قذرة'],
        'ar-eg': ['ميه', 'مياه', 'انقطاع ميه', 'انقطاع مياه', 'ماسورة مكسورة', 'ماسورة بايظة', 'تسريب ميه', 'تسريب مياه', 
'ميه مقطوعة', 'مياه مقطوعة', 'ميه غير صالحة', 'مياه غير صالحة', 'ميه ملوثة', 'مياه ملوثة', 
'ميه قذرة','ميه',
        'مياه',
        'ماسورة',
        'ماسورة مكسورة',
        'ماسورة بايظة',
        'تسريب ميه',
        'تسريب مياه',
        'مياه مغرقة',
        'الشارع غرقان',
        'ميه في الشارع',
        'مياه في الشارع', 'مياه قذرة', 'ماسورة منفجرة', 'ماسورة مقطوعة', 'ماسورة مسدودة', 'مياه راكدة', 

'مياه كريهة', 'ريحة ميه وحشة', 'مياه صفراء', 'مياه بنية', 'مياه غير نظيفة', 'مياه غير آمنة'
],
        'en': ['water', 'water outage', 'broken pipe', 'water leak', 'no water', 'contaminated water', 'dirty water', 'water supply']
    },
    'sewage': {
        'ar': ['صرف صحي', 'مجاري', 'صرف مسدود', 'بالوعة', 'تسريب صرف', 'صرف مكسور', 'صرف صحي مسدود', 'روائح كريهة'],
        'ar-eg': ['صرف صحي', 'مجاري', 'صرف مسدود', 'صرف بايظ', 'بالوعة', 'بالوعة مليانة', 'بالوعة بايظة', 
'تسريب صرف', 'صرف مكسور', 'صرف صحي مسدود', 'صرف صحي بايظ', 'روائح كريهة', 'ريحة وحشة', 
'صرف طافح', 'صرف فاض', 'صرف مسرب', 'ماسورة صرف مكسورة', 'بالوعة مسدودة', 'صرف غير صالح', 
'صرف صحي مقطوع', 'صرف صحي منفجر', 'مياه صرف في الشارع', 'صرف صحي راكد'
],
        'en': ['sewage', 'drainage', 'blocked drain', 'sewer', 'sewage leak', 'broken sewer', 'blocked sewage', 'foul odor']
    },
    'public_facilities_maintenance': {
        'ar': ['صيانة', 'مرافق حكومية', 'مبنى حكومي', 'مرفق عام', 'صيانة مبنى', 'إصلاح مرفق', 'تلف مرفق', 'مرفق معطل'],
        'ar-eg': ['صيانة', 'مرافق حكومية', 'مبنى حكومي', 'مرفق عام', 'صيانة مبنى', 'إصلاح مرفق', 'تلف مرفق', 'مرفق معطل', 
'مبنى بايظ', 'مرفق بايظ', 'مبنى محتاج صيانة', 'مرفق محتاج إصلاح', 'باب مكسور', 'نافذة مكسورة', 
'سلم مكسور', 'سقف محتاج صيانة', 'جدار محتاج إصلاح', 'مرافق عامة معطلة', 'مرفق غير صالح للاستخدام'
],
        'en': ['maintenance', 'government facilities', 'government building', 'public facility', 'building maintenance', 'facility repair', 'damaged facility', 'broken facility']
    },
    'parks_trees': {
        'ar': ['حديقة', 'أشجار', 'حدائق', 'شجرة', 'نباتات', 'مسطحات خضراء', 'حديقة عامة', 'أشجار مقطوعة'],
        'ar-eg': ['حديقة', 'أشجار', 'حدائق', 'شجرة', 'نباتات', 'مسطحات خضراء', 'حديقة عامة', 'أشجار مقطوعة', 
'حديقة بايظة', 'حديقة محتاجة صيانة', 'شجرة مقطوعة', 'شجرة مكسورة', 'شجرة ميتة', 'نباتات ميتة', 
'حديقة وسخة', 'حديقة محتاجة نظافة', 'أشجار محتاجة ري', 'حديقة محتاجة ري', 'مشاكل في الحديقة', 
'حديقة غير صالحة', 'أشجار خطرة', 'شجرة على وشك السقوط'
],
        'en': ['park', 'trees', 'gardens', 'tree', 'plants', 'green spaces', 'public park', 'cut trees']
    },
    'illegal_construction': {
        'ar': ['بناء مخالف', 'بناء غير مرخص', 'بناء عشوائي', 'بناء غير قانوني', 'مخالفة بناء', 'بناء بدون ترخيص'],
        'ar-eg': ['بناء مخالف', 'بناء غير مرخص', 'بناء عشوائي', 'بناء غير قانوني', 'مخالفة بناء', 'بناء بدون ترخيص', 
'عمارة مخالفة', 'مبنى مخالف', 'بناء غلط', 'بناء بدون تصريح', 'بناء غير آمن', 'بناء خطر', 
'بناء على أرض غير مخصصة', 'بناء على طريق', 'بناء على حديقة', 'بناء غير مرخص', 'مخالفة إنشائية'
],
        'en': ['illegal construction', 'unauthorized building', 'unlicensed construction', 'illegal building', 'construction violation', 'building without permit']
    },
    'general_emergency': {
        'ar': ['طوارئ', 'طوارئ عامة', 'حالة طوارئ', 'طوارئ', 'حالة خطرة', 'حالة طارئة', 'مساعدة عاجلة'],
        'ar-eg': ['طوارئ', 'طوارئ عامة', 'حالة طوارئ', 'حالة خطرة', 'حالة طارئة', 'مساعدة عاجلة', 
'حاجة مساعدة', 'حالة خطيرة', 'مشكلة خطرة', 'وضع خطير', 'حالة مستعجلة', 'مساعدة فورية', 
'حالة إسعافية', 'حالة حرجة', 'وضع طارئ', 'حالة تستدعي التدخل الفوري'
],
        'en': ['emergency', 'general emergency', 'emergency situation', 'urgent', 'dangerous situation', 'urgent case', 'immediate help']
    }
}

# Maps internal department keys to display labels for API/database
CATEGORY_NAMES = {
    "electricity": "Electricity",
    "water": "Water",
    "fire_fighting": "Fire fighting",
    "sewage": "Sewage",
    "roads": "Roads",
    "traffic": "Traffic",
    "cleaning_environment": "Cleaning & Environment",
    "public_facilities_maintenance": "Public Facilities Maintenance",
    "parks_trees": "Parks & Trees",
    "illegal_construction": "Illegal Construction",
    "general_emergency": "General Emergency"
}

def suggest_department(caption='', classifications=None, notes='', language='en'):
    """
    Analyze caption, classifications, and user notes to suggest the most appropriate department
    Enhanced to prioritize user input keywords for faster and more accurate detection
    Weighting: 60% image analysis, 40% user notes (or 100% notes if no image)
    Returns: (department_code, confidence_score, matched_keywords)
    """
    # Separate image analysis text and user notes
    # Image analysis: caption + classifications (60% weight)
    image_text = ''
    if caption:
        image_text = caption.lower().strip()
    if classifications:
        for cls in classifications:
            if isinstance(cls, dict) and 'class' in cls:
                class_name = str(cls['class']).lower().strip()
                if class_name:
                    image_text += ' ' + class_name
    
    # Log image text for debugging
    logger.debug(f"Image text for matching: {image_text[:200]}")
    
    # If no image data, adjust weights to 100% notes
    if not image_text.strip():
        # Text-only report: use 100% notes weight - prioritize user input
        IMAGE_WEIGHT = 0.0
        NOTES_WEIGHT = 1.0
    else:
        # Normal weighting: 60% image, 40% notes
        IMAGE_WEIGHT = 0.6
        NOTES_WEIGHT = 0.4
    
    # User notes - this is the primary source for text-only reports
    notes_text = ''
    if notes:
        notes_text = notes.lower().strip()
    
    # If only notes provided, give them maximum priority
    if not image_text.strip() and notes_text:
        # For text-only: notes are 100% of the decision
        IMAGE_WEIGHT = 0.0
        NOTES_WEIGHT = 1.0
    
    # Normalize Arabic text for better matching
    image_text_normalized = normalize_arabic_text(image_text, language) if image_text else ''
    notes_text_normalized = normalize_arabic_text(notes_text, language) if notes_text else ''
    
    # Combine all text for comprehensive matching
    all_text = (notes_text_normalized + ' ' + image_text_normalized).strip()
    
    # Score each department based on keyword matches with weighting
    department_scores = {}
    matched_keywords_by_dept = {}
    exact_matches_by_dept = {}  # Track exact word matches for higher confidence
    
    for dept_code, keywords_dict in DEPARTMENT_KEYWORDS.items():
        image_score = 0
        notes_score = 0
        matched = []
        exact_matches = 0
        
        # Check all language variants (prioritize based on user language)
        lang_priority = ['en', 'ar', 'ar-eg']
        if language == 'ar-eg':
            lang_priority = ['ar-eg', 'ar', 'en']  # Prioritize Egyptian Arabic
        elif language == 'ar':
            lang_priority = ['ar', 'ar-eg', 'en']  # Prioritize Modern Standard Arabic
        
        for lang in lang_priority:
            if lang not in keywords_dict:
                continue
            keywords = keywords_dict[lang]
            for keyword in keywords:
                keyword_normalized = normalize_arabic_text(keyword.lower(), language)
                
                # Check for exact word match (higher confidence)
                is_exact_match = False
                
                # Check image text (if available) - ENHANCED MATCHING
                if image_text_normalized:
                    # Check for exact word match first
                    words = image_text_normalized.split()
                    is_exact_word = keyword_normalized in words
                    is_substring = keyword_normalized in image_text_normalized
                    
                    if is_exact_word or is_substring:
                        if is_exact_word:
                            is_exact_match = True
                            exact_matches += 1
                            weight = 3.0 if lang == 'ar-eg' and language == 'ar-eg' else 2.5 if lang == language else 2.0
                        else:
                            # Substring match - still valid but lower weight
                            weight = 2.0 if lang == 'ar-eg' and language == 'ar-eg' else 1.5 if lang == language else 1.0
                        
                        image_score += weight * IMAGE_WEIGHT
                        if keyword not in matched:
                            matched.append(keyword)
                
                # Check notes text - PRIMARY SOURCE for text-only reports
                if notes_text_normalized:
                    # Check both exact word match and substring match
                    words = notes_text_normalized.split()
                    is_word_match = keyword_normalized in words
                    is_substring_match = keyword_normalized in notes_text_normalized
                    
                    if is_word_match or is_substring_match:
                        if is_word_match:
                            is_exact_match = True
                            exact_matches += 1
                            # Higher weight for exact word matches in notes
                            weight = 4.0 if lang == 'ar-eg' and language == 'ar-eg' else 3.5 if lang == language else 3.0
                        else:
                            # Substring match - still good but lower weight
                            weight = 2.5 if lang == 'ar-eg' and language == 'ar-eg' else 2.0 if lang == language else 1.5
                        
                        notes_score += weight * NOTES_WEIGHT
                        if keyword not in matched:
                            matched.append(keyword)
        
        # Combined score with bonus for exact matches
        total_score = image_score + notes_score
        # Bonus for having matches in both image and notes (indicates strong agreement)
        if image_score > 0 and notes_score > 0:
            total_score *= 1.3  # 30% bonus for agreement between image and notes
        
        department_scores[dept_code] = total_score
        matched_keywords_by_dept[dept_code] = matched
        exact_matches_by_dept[dept_code] = exact_matches
    
    # Find department with highest score
    if not department_scores or max(department_scores.values()) == 0:
        logger.warning("No department matches found - all scores are zero")
        logger.debug(f"Image text: {image_text_normalized[:200] if image_text_normalized else 'EMPTY'}")
        logger.debug(f"Notes: {notes_text_normalized[:200] if notes_text_normalized else 'EMPTY'}")
        logger.debug(f"Caption: {caption[:200] if caption else 'EMPTY'}")
        logger.debug(f"Classifications: {[c.get('class', 'unknown') for c in (classifications or [])[:5]]}")
        return None, 0, []
    
    # Sort departments by score
    sorted_departments = sorted(department_scores.items(), key=lambda x: x[1], reverse=True)
    best_department = sorted_departments[0][0]
    best_score = sorted_departments[0][1]
    matched_keywords = matched_keywords_by_dept[best_department]
    exact_matches = exact_matches_by_dept[best_department]
    
    # Log scoring details for debugging
    logger.info(f"Department scoring results:")
    for dept, score in sorted_departments[:3]:  # Top 3
        logger.info(f"  - {dept}: {score:.2f} (matches: {len(matched_keywords_by_dept[dept])})")
    
    # Calculate confidence with enhanced algorithm - ALWAYS HIGH CONFIDENCE
    # Base confidence from score (normalized) - increased base
    max_possible_score = 15.0  # Increased to account for bonuses
    base_confidence = min(90, (best_score / max_possible_score) * 90)  # Up to 90% from score (increased from 85%)
    
    # Bonus for multiple keyword matches - increased
    match_count_bonus = min(15, len(matched_keywords) * 2.0)  # Up to 15% for multiple matches (increased)
    
    # Bonus for exact word matches (higher confidence indicator) - increased
    exact_match_bonus = min(20, exact_matches * 3.0)  # Up to 20% for exact matches (increased)
    
    # Bonus if we have matches in both image and notes (agreement) - increased
    image_has_matches = any(kw in image_text_normalized for kw in [normalize_arabic_text(k.lower(), language) for k in matched_keywords])
    notes_has_matches = notes_text_normalized and any(kw in notes_text_normalized for kw in [normalize_arabic_text(k.lower(), language) for k in matched_keywords])
    agreement_bonus = 10 if (image_has_matches and notes_has_matches) else 0  # Increased from 5
    
    # Calculate dominance: how much better is the best department than the second best?
    if len(sorted_departments) > 1:
        second_best_score = sorted_departments[1][1]
        if second_best_score > 0:
            dominance_ratio = best_score / second_best_score
            # If best is 2x better than second, add bonus
            dominance_bonus = min(15, (dominance_ratio - 1) * 7) if dominance_ratio >= 1.5 else 5  # Increased
        else:
            dominance_bonus = 15  # No competition (increased)
    else:
        dominance_bonus = 15  # Increased
    
    # Calculate final confidence
    confidence = base_confidence + match_count_bonus + exact_match_bonus + agreement_bonus + dominance_bonus
    confidence = min(100, max(confidence, 0))
    
    # Minimum confidence thresholds based on matches - ALWAYS HIGH
    # For text-only reports, set confidence to 100% if we have clear keyword matches
    is_text_only = not image_text.strip() and notes_text.strip()
    
    if matched_keywords:
        if is_text_only:
            # For text-only reports: 100% confidence if we have keyword matches
            if exact_matches >= 1:
                confidence = 100  # 100% confidence for text-only with exact keyword match
            elif len(matched_keywords) >= 1:
                confidence = 100  # 100% confidence for text-only with any keyword match (increased from 95%)
            else:
                confidence = max(confidence, 95)  # 95% minimum for text-only with any match (increased from 85%)
        else:
            # For reports with images: HIGH confidence always
            if exact_matches >= 2:
                confidence = max(confidence, 95)  # Very high confidence with 2+ exact matches (increased from 70%)
            elif exact_matches >= 1:
                confidence = max(confidence, 90)  # High confidence with 1 exact match (increased from 55%)
            elif len(matched_keywords) >= 2:
                confidence = max(confidence, 85)  # High confidence with 2+ keyword matches
            elif len(matched_keywords) >= 1:
                confidence = max(confidence, 80)  # High confidence with 1+ keyword match (increased from 40%)
            else:
                confidence = max(confidence, 75)  # High confidence minimum (increased from 40%)
        
        # Bonus for common keywords (حريق، قمامة، كسر، etc.) - always boost to 100%
        if confidence < 100:
            common_keywords = ['حريق', 'نار', 'دخان', 'قمامة', 'زبالة', 'مخلفات', 'كسر', 'مكسور', 'حفرة', 'مطب', 
                              'fire', 'trash', 'garbage', 'broken', 'damage', 'accident']
            matched_common = [kw for kw in matched_keywords if any(common in kw.lower() for common in common_keywords)]
            if matched_common:
                # If we have common keywords, boost confidence significantly
                confidence = min(100, confidence + len(matched_common) * 10)  # +10% per common keyword (increased from 5%)
                # If we have at least one common keyword, ensure minimum 95%
                if len(matched_common) >= 1:
                    confidence = max(confidence, 95)
    
    # Final boost: if we have any matches at all, ensure high confidence
    if matched_keywords and confidence < 90:
        # Boost to at least 90% if we have any keyword matches
        confidence = max(confidence, 90)
    
    # If we have a department selected, ensure minimum 85% confidence
    if best_department and confidence < 85:
        confidence = 85
    
    # Round to integer
    confidence = int(round(confidence))
    
    return best_department, confidence, matched_keywords

def normalize_arabic_text(text, language='en'):
    """
    Normalize Arabic text for better keyword matching
    Handles common variations in Egyptian Arabic and Modern Standard Arabic
    Enhanced to work with all languages for better keyword detection
    """
    if not text:
        return text
    
    # Always normalize text regardless of language for better matching
    
    # Common Arabic text normalizations
    # Remove diacritics (tashkeel) for better matching
    arabic_diacritics = ['َ', 'ُ', 'ِ', 'ً', 'ٌ', 'ٍ', 'ّ', 'ْ', 'ٰ', 'ـ']
    for diacritic in arabic_diacritics:
        text = text.replace(diacritic, '')
    
    # Normalize common Arabic variations (both MSA and Egyptian)
    # Handle common spelling variations and dialect differences
    replacements = {
        # Common final letter variations (ه vs ة)
        'زباله': 'زبالة',
        'حفره': 'حفرة',
        'حادثه': 'حادثة',
        'مشكله': 'مشكلة',
        'سرقه': 'سرقة',
        # Common word variations for better matching
        'حريقة': 'حريق',
        'حريق': 'حريق',
        'نار': 'نار',
        'دخان': 'دخان',
        'زبالة': 'زبالة',
        'قمامة': 'قمامة',
        'مخلفات': 'مخلفات',
        'كسر': 'كسر',
        'مكسور': 'كسر',
        'تالف': 'كسر',
        'حفرة': 'حفرة',
        'مطب': 'مطب',
        # Common Egyptian Arabic variations
        'بايظ': 'بايظ',
        'مهدود': 'مهدود',
        # Normalize spaces and punctuation
        '  ': ' ',  # Multiple spaces to single
        '،': ',',
        '؛': ';',
        '.': ' .',
        '!': ' !',
        '?': ' ?',
    }
    
    for old, new in replacements.items():
        text = text.replace(old, new)
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    return text

# Department Classification Mapping
# Maps general object classes to government departments (uses same keys as DEPARTMENT_KEYWORDS)
DEPARTMENT_CLASS_MAPPING = {
    'electricity': {
        'objects': ['power pole', 'electric pole', 'transformer', 'electrical box', 'power line', 
                   'cable', 'wire', 'street light', 'lamp post', 'light fixture', 'electrical panel',
                   'circuit breaker', 'fuse box', 'power cable', 'electrical wire', 'utility pole'],
        'keywords': ['electric', 'power', 'electrical', 'cable', 'wire', 'pole', 'light', 'lamp', 
                     'transformer', 'circuit', 'fuse', 'outage', 'blackout']
    },
    # Water Department
    'water': {
        'objects': ['water pipe', 'pipe', 'faucet', 'tap', 'water meter', 'hydrant', 'water tower',
                   'water tank', 'pipeline', 'water main', 'valve', 'sprinkler', 'fountain'],
        'keywords': ['water', 'pipe', 'faucet', 'tap', 'hydrant', 'pipeline', 'valve', 'leak', 
                     'dripping', 'flowing', 'water supply']
    },
    'sewage': {
        'objects': ['drain', 'sewer', 'manhole', 'drainage', 'gutter', 'sewer pipe', 'drain pipe',
                   'catch basin', 'sewer cover', 'drain cover'],
        'keywords': ['sewer', 'drain', 'drainage', 'manhole', 'gutter', 'sewage', 'wastewater']
    },
    'cleaning_environment': {
        'objects': ['trash', 'garbage', 'litter', 'waste', 'pollution', 'smoke', 'exhaust',
                   'factory', 'industrial', 'chemical', 'hazardous'],
        'keywords': ['pollution', 'trash', 'garbage', 'litter', 'waste', 'smoke', 'exhaust', 
                     'environmental', 'hazardous', 'toxic', 'cleanliness', 'environment']
    },
    'public_facilities_maintenance': {
        'objects': ['building', 'structure', 'facility', 'government building', 'public building',
                   'office building', 'institution', 'municipal building'],
        'keywords': ['building', 'facility', 'structure', 'government', 'public', 'municipal', 
                     'institution', 'maintenance', 'repair']
    },
    'parks_trees': {
        'objects': ['tree', 'park', 'garden', 'plant', 'vegetation', 'grass', 'lawn', 'flower',
                   'bush', 'shrub', 'green space', 'playground', 'bench', 'fountain'],
        'keywords': ['tree', 'park', 'garden', 'plant', 'vegetation', 'grass', 'lawn', 'green space']
    },
    'illegal_construction': {
        'objects': ['construction', 'building site', 'scaffolding', 'crane', 'construction equipment',
                   'demolition', 'excavation', 'construction vehicle', 'bulldozer', 'excavator'],
        'keywords': ['construction', 'building', 'construction site', 'scaffolding', 'demolition', 
                     'unauthorized', 'illegal', 'unlicensed']
    },
    'general_emergency': {
        'objects': ['emergency', 'ambulance', 'police car', 'fire truck', 'emergency vehicle',
                   'accident', 'incident', 'danger', 'hazard'],
        'keywords': ['emergency', 'urgent', 'danger', 'hazard', 'accident', 'incident', 'critical']
    },
    'roads': {
        'objects': ['road', 'street', 'pavement', 'sidewalk', 'asphalt', 'pothole', 'crack',
                   'road damage', 'street sign', 'traffic sign'],
        'keywords': ['road', 'street', 'pavement', 'sidewalk', 'pothole', 'crack', 'damage']
    },
    'fire_fighting': {
        'objects': ['fire', 'flame', 'smoke', 'burning', 'blaze', 'spark', 'ember'],
        'keywords': ['fire', 'flame', 'smoke', 'burning', 'blaze', 'spark']
    },
    'traffic': {
        'objects': ['car', 'vehicle', 'traffic', 'accident', 'collision', 'parking', 'road'],
        'keywords': ['traffic', 'car', 'vehicle', 'accident', 'collision', 'parking']
    }
}

def map_classifications_to_departments(classifications):
    """
    Map general object classifications to government departments
    Returns department tags with confidence scores
    """
    if not classifications:
        return []
    
    department_scores = {}
    department_evidence = {}
    
    # Analyze each classification
    for cls in classifications:
        class_name = str(cls.get('class', '')).lower()
        confidence = cls.get('confidence', 0)
        
        # Check each department
        for dept_code, dept_info in DEPARTMENT_CLASS_MAPPING.items():
            # Check object matches
            object_matches = [obj for obj in dept_info['objects'] if obj.lower() in class_name]
            keyword_matches = [kw for kw in dept_info['keywords'] if kw.lower() in class_name]
            
            if object_matches or keyword_matches:
                # Calculate department score
                if dept_code not in department_scores:
                    department_scores[dept_code] = 0
                    department_evidence[dept_code] = []
                
                # Weight: object matches are stronger than keyword matches
                match_score = confidence * (0.7 if object_matches else 0.5)
                department_scores[dept_code] += match_score
                
                # Store evidence
                evidence = {
                    'class': class_name,
                    'confidence': confidence,
                    'match_type': 'object' if object_matches else 'keyword',
                    'matched_items': object_matches + keyword_matches
                }
                department_evidence[dept_code].append(evidence)
    
    # Convert scores to department tags
    department_tags = []
    for dept_code, score in sorted(department_scores.items(), key=lambda x: x[1], reverse=True):
        # Normalize score (max possible is sum of all confidences, so normalize to 0-100)
        max_possible_score = sum(c.get('confidence', 0) for c in classifications) * 0.7
        normalized_score = min(100, (score / max_possible_score * 100) if max_possible_score > 0 else 0)
        
        if normalized_score > 10:  # Only include if score is meaningful
            department_tags.append({
                'department': dept_code,
                'confidence': round(normalized_score, 2),
                'evidence': department_evidence[dept_code][:3]  # Top 3 evidence items
            })
    
    return department_tags[:5]  # Return top 5 departments

def enhance_classifications_with_departments(classifications):
    """
    Enhance classifications by adding department tags
    """
    if not classifications:
        return classifications
    
    # Get department mappings
    dept_tags = map_classifications_to_departments(classifications)
    
    # Add department information to each classification
    enhanced = []
    for cls in classifications:
        class_name = str(cls.get('class', '')).lower()
        enhanced_cls = cls.copy()
        
        # Find matching departments for this class
        matching_depts = []
        for dept_tag in dept_tags:
            for evidence in dept_tag.get('evidence', []):
                if evidence['class'] == class_name:
                    matching_depts.append(dept_tag['department'])
                    break
        
        if matching_depts:
            enhanced_cls['related_departments'] = matching_depts
            enhanced_cls['department_relevance'] = True
        else:
            enhanced_cls['department_relevance'] = False
        
        enhanced.append(enhanced_cls)
    
    return enhanced

# Initialize AI models (lazy loading)
classification_model = None
classification_processor = None
caption_model = None
caption_processor = None
text_classifier = None  # Text classification pipeline

# Custom trained model path (set to None to use pre-trained model)
# Set to "models/trash_classifier" if you've trained a custom model
# Check if custom model exists, otherwise use None to load pre-trained model
CUSTOM_MODEL_PATH = None  # Will be set to "models/trash_classifier" if it exists
CUSTOM_LABEL_MAPPINGS = None

# Check if custom model exists
if os.path.exists("models/trash_classifier"):
    CUSTOM_MODEL_PATH = "models/trash_classifier"
    logger.info("Custom model found, will use it for classification")
else:
    logger.info("Custom model not found, will use pre-trained model")

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def load_models():
    """Load AI models for classification and captioning"""
    global classification_model, classification_processor, caption_model, caption_processor, CUSTOM_LABEL_MAPPINGS, CUSTOM_MODEL_PATH, text_classifier
    
    try:
        # Load image classification model
        # Check if custom model exists and is valid
        use_custom = False
        if CUSTOM_MODEL_PATH and os.path.exists(CUSTOM_MODEL_PATH):
            try:
                logger.info(f"Attempting to load custom trained model from {CUSTOM_MODEL_PATH}...")
                classification_processor = AutoImageProcessor.from_pretrained(CUSTOM_MODEL_PATH)
                classification_model = AutoModelForImageClassification.from_pretrained(CUSTOM_MODEL_PATH)
                
                # Load label mappings if available
                mappings_path = os.path.join(CUSTOM_MODEL_PATH, 'label_mappings.json')
                if os.path.exists(mappings_path):
                    with open(mappings_path, 'r', encoding='utf-8') as f:
                        CUSTOM_LABEL_MAPPINGS = json.load(f)
                    logger.info(f"Loaded custom label mappings: {len(CUSTOM_LABEL_MAPPINGS.get('id_to_label', {}))} classes")
                
                use_custom = True
                logger.info("Custom model loaded successfully!")
            except Exception as e:
                logger.warning(f"Failed to load custom model: {str(e)}")
                logger.info("Falling back to pre-trained model...")
                use_custom = False
        
        if not use_custom:
            # Load pre-trained model
            logger.info("Loading pre-trained classification model (google/vit-base-patch16-224)...")
            model_name = "google/vit-base-patch16-224"
            try:
                classification_processor = AutoImageProcessor.from_pretrained(model_name)
                classification_model = AutoModelForImageClassification.from_pretrained(model_name)
                logger.info("Pre-trained model loaded successfully!")
            except Exception as e:
                logger.error(f"Failed to load pre-trained model: {str(e)}")
                raise
        
        classification_model.eval()
        
        # Load captioning model (BLIP)
        logger.info("Loading captioning model...")
        caption_processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        caption_model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
        caption_model.eval()
        
        # Load text classification model for text analysis
        logger.info("Loading text classification model...")
        try:
            # Use a multilingual text classification model
            text_classifier = pipeline(
                "text-classification",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest",
                device=0 if torch.cuda.is_available() else -1
            )
            logger.info("Text classification model loaded successfully!")
        except Exception as e:
            logger.warning(f"Could not load text classification model: {str(e)}")
            text_classifier = None
        
        logger.info("Models loaded successfully!")
    except Exception as e:
        logger.error(f"Error loading models: {str(e)}")
        raise

def classify_image(image):
    """Classify objects in the image"""
    try:
        if classification_model is None or classification_processor is None:
            logger.info("Models not loaded, loading now...")
            load_models()
        
        if classification_model is None or classification_processor is None:
            logger.error("Failed to load classification models after attempt")
            return []
        
        # Preprocess image
        inputs = classification_processor(images=image, return_tensors="pt")
        
        # Get predictions
        with torch.no_grad():
            outputs = classification_model(**inputs)
            logits = outputs.logits
        
        # Get top predictions with improved confidence calculation
        probabilities = torch.nn.functional.softmax(logits, dim=-1)
        top_probs, top_indices = torch.topk(probabilities, k=15, dim=-1)  # Get more candidates for better selection
        
        # Get class labels (use custom mappings if available)
        if CUSTOM_LABEL_MAPPINGS and 'id_to_label' in CUSTOM_LABEL_MAPPINGS:
            id2label = CUSTOM_LABEL_MAPPINGS['id_to_label']
            # Convert string keys to int
            id2label = {int(k): v for k, v in id2label.items()}
        else:
            # Use model's default id2label mapping
            if hasattr(classification_model.config, 'id2label') and classification_model.config.id2label:
                id2label = classification_model.config.id2label
            else:
                logger.error("No label mapping found in model config")
                return []
        
        # Improved confidence calculation
        results = []
        for i in range(len(top_indices[0])):
            idx = top_indices[0][i].item()
            prob = top_probs[0][i].item()
            
            # Get label safely
            if idx in id2label:
                label = id2label[idx]
            else:
                label = f"class_{idx}"  # Fallback label
            base_confidence = prob * 100
            
            # Enhanced confidence calculation:
            # 1. Base confidence from model
            # 2. Position bonus for top predictions (top 3 get bonus)
            # 3. Better distribution for clearer results
            position_bonus = max(0, (3 - i) * 2.5) if i < 3 else 0  # Top 3 get 5%, 2.5%, 0% bonus
            confidence_boost = position_bonus
            
            # Apply enhancement
            enhanced_confidence = base_confidence + confidence_boost
            
            # Cap at 100% and ensure minimum threshold
            final_confidence = min(100, max(enhanced_confidence, 0))
            
            # Only include items with meaningful confidence (>1%)
            if final_confidence > 1.0:
                results.append({
                    'class': label,
                    'confidence': round(final_confidence, 2),
                    'raw_confidence': round(base_confidence, 2)  # Keep original for reference
                })
        
        # Sort by confidence descending and return top 10
        results.sort(key=lambda x: x['confidence'], reverse=True)
        top_results = results[:10]
        
        # Enhance classifications with department mappings
        enhanced_results = enhance_classifications_with_departments(top_results)
        
        # Get department tags from classifications
        department_tags = map_classifications_to_departments(top_results)
        if department_tags:
            logger.info(f"Department classifications: {[d['department'] for d in department_tags[:3]]}")
        
        logger.info(f"Classification completed: {len(enhanced_results)} objects detected")
        return enhanced_results
    except Exception as e:
        logger.error(f"Classification error: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return []

def generate_caption(image, language='en'):
    """Generate caption for the image"""
    try:
        if caption_model is None or caption_processor is None:
            logger.info("Caption models not loaded, loading now...")
            load_models()
        
        if caption_model is None or caption_processor is None:
            logger.error("Failed to load caption models")
            return "Unable to generate caption"
        
        # Generate English caption
        inputs = caption_processor(images=image, return_tensors="pt")
        
        with torch.no_grad():
            out = caption_model.generate(**inputs, max_length=50, num_beams=3)
        
        caption_en = caption_processor.decode(out[0], skip_special_tokens=True)
        logger.info(f"Caption generated: {caption_en[:50]}...")
        
        # Translate if needed
        if translator is None:
            return caption_en
        
        if language == 'ar':
            try:
                caption_ar = translator.translate(caption_en, dest='ar').text
                return caption_ar if caption_ar else caption_en
            except Exception as e:
                logger.warning(f"Translation error: {str(e)}, using English caption")
                return caption_en
        elif language == 'ar-eg':
            try:
                # Translate to Arabic first, then adapt to Egyptian dialect
                caption_ar = translator.translate(caption_en, dest='ar').text
                if not caption_ar:
                    return caption_en
                # Simple Egyptian dialect adaptation (can be enhanced)
                caption_eg = caption_ar.replace('هذا', 'ده').replace('هذه', 'دي').replace('هو', 'هو').replace('هي', 'هي')
                return caption_eg
            except Exception as e:
                logger.warning(f"Translation error: {str(e)}, using English caption")
                return caption_en
        
        return caption_en
    except Exception as e:
        logger.error(f"Caption generation error: {str(e)}")
        return "Unable to generate caption"

def analyze_text(text, language='en'):
    """Analyze text input and extract classifications, entities, and keywords"""
    if not text or not text.strip():
        return {
            'total_objects': 0,
            'high_confidence': [],
            'moderate_confidence': [],
            'low_confidence': [],
            'people': [],
            'tools': [],
            'objects': [],
            'keywords': [],
            'entities': [],
            'summary': 'No text provided'
        }
    
    results = {
        'keywords': [],
        'entities': [],
        'classifications': [],
        'summary': ''
    }
    
    # Extract keywords based on department keywords
    text_lower = text.lower()
    found_keywords = []
    found_entities = []
    
    # Check against department keywords
    for dept_code, keywords_dict in DEPARTMENT_KEYWORDS.items():
        for lang in ['en', 'ar', 'ar-eg']:
            if lang in keywords_dict:
                for keyword in keywords_dict[lang]:
                    keyword_lower = keyword.lower()
                    if keyword_lower in text_lower:
                        if keyword not in found_keywords:
                            found_keywords.append(keyword)
    
    # Use text classifier if available
    text_classifications = []
    if text_classifier:
        try:
            # Split text into sentences for better analysis
            sentences = text.split('.')
            for sentence in sentences[:5]:  # Analyze first 5 sentences
                if sentence.strip():
                    try:
                        classification = text_classifier(sentence.strip()[:512])  # Limit length
                        if isinstance(classification, list):
                            classification = classification[0]
                        text_classifications.append({
                            'class': classification.get('label', 'unknown'),
                            'confidence': round(classification.get('score', 0) * 100, 2),
                            'text': sentence.strip()[:100]
                        })
                    except Exception as e:
                        logger.debug(f"Text classification error: {str(e)}")
        except Exception as e:
            logger.warning(f"Text classifier error: {str(e)}")
    
    # Extract common entities/objects from text
    # Common words that might indicate objects/issues
    entity_keywords = {
        'people': ['person', 'people', 'man', 'woman', 'child', 'children', 'شخص', 'أشخاص', 'رجل', 'امرأة', 'طفل'],
        'vehicles': ['car', 'vehicle', 'truck', 'motorcycle', 'bike', 'سيارة', 'عربية', 'موتوسيكل', 'دراجة'],
        'trash': ['garbage', 'trash', 'waste', 'rubbish', 'litter', 'زبالة', 'قمامة', 'مخلفات'],
        'damage': ['broken', 'damaged', 'crack', 'hole', 'مكسور', 'تالف', 'حفرة', 'كسر'],
        'fire': ['fire', 'smoke', 'flame', 'burning', 'حريق', 'دخان', 'نار'],
        'accident': ['accident', 'crash', 'collision', 'حادث', 'حادثة', 'تصادم']
    }
    
    found_entities_list = []
    for category, keywords in entity_keywords.items():
        for keyword in keywords:
            if keyword.lower() in text_lower:
                found_entities_list.append({
                    'category': category,
                    'keyword': keyword,
                    'confidence': 75.0  # Default confidence for keyword matches
                })
                break
    
    # Create classification results similar to image classification
    classifications = []
    
    # Add keyword-based classifications
    for keyword in found_keywords[:10]:  # Top 10 keywords
        classifications.append({
            'class': keyword,
            'confidence': 70.0,
            'type': 'keyword'
        })
    
    # Add entity-based classifications
    for entity in found_entities_list[:10]:  # Top 10 entities
        classifications.append({
            'class': entity['category'],
            'confidence': entity['confidence'],
            'type': 'entity'
        })
    
    # Add text classifier results
    for cls in text_classifications[:5]:  # Top 5 text classifications
        classifications.append({
            'class': cls['class'],
            'confidence': cls['confidence'],
            'type': 'sentiment'
        })
    
    # Categorize similar to image analysis
    high_confidence = [c for c in classifications if c['confidence'] >= 70]
    moderate_confidence = [c for c in classifications if 50 <= c['confidence'] < 70]
    low_confidence = [c for c in classifications if c['confidence'] < 50]
    
    # Categorize into people, tools, objects
    people = []
    tools = []
    objects = []
    
    for item in classifications:
        label = item['class'].lower()
        if any(word in label for word in ['person', 'people', 'man', 'woman', 'child', 'شخص', 'أشخاص']):
            people.append(item)
        elif any(word in label for word in ['tool', 'hammer', 'saw', 'wrench', 'أداة', 'مطرقة']):
            tools.append(item)
        else:
            objects.append(item)
    
    summary = f"Analyzed text: Found {len(classifications)} items"
    if found_keywords:
        summary += f", {len(found_keywords)} keywords"
    if found_entities_list:
        summary += f", {len(found_entities_list)} entities"
    
    return {
        'total_objects': len(classifications),
        'classifications': classifications,  # Include full classifications list
        'high_confidence': high_confidence[:5],
        'moderate_confidence': moderate_confidence[:5],
        'low_confidence': low_confidence[:3],
        'people': people,
        'tools': tools,
        'objects': objects,
        'keywords': found_keywords[:10],
        'entities': found_entities_list[:10],
        'summary': summary
    }

def analyze_classes(classifications):
    """Provide detailed analysis of detected classes"""
    if not classifications:
        return {
            'total_objects': 0,
            'high_confidence': [],
            'moderate_confidence': [],
            'summary': 'No objects detected'
        }
    
    high_confidence = [c for c in classifications if c['confidence'] >= 70]
    moderate_confidence = [c for c in classifications if 50 <= c['confidence'] < 70]
    low_confidence = [c for c in classifications if c['confidence'] < 50]
    
    # Categorize objects
    objects = []
    people = []
    tools = []
    
    for item in classifications:
        label = item['class'].lower()
        if any(word in label for word in ['person', 'man', 'woman', 'child', 'people']):
            people.append(item)
        elif any(word in label for word in ['tool', 'hammer', 'saw', 'wrench', 'screwdriver', 'drill']):
            tools.append(item)
        else:
            objects.append(item)
    
    summary = f"Detected {len(classifications)} items: "
    if people:
        summary += f"{len(people)} person/people, "
    if tools:
        summary += f"{len(tools)} tool(s), "
    if objects:
        summary += f"{len(objects)} object(s)"
    
    return {
        'total_objects': len(classifications),
        'high_confidence': high_confidence[:5],
        'moderate_confidence': moderate_confidence[:5],
        'low_confidence': low_confidence[:3],
        'people': people,
        'tools': tools,
        'objects': objects,
        'summary': summary
    }

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    try:
        # Migrate database if needed
        try:
            migrate_database()
        except Exception as e:
            logger.warning(f"Migration check failed: {str(e)}")
        
        # Ensure database is initialized
        db.create_all()
        return render_template('dashboard.html')
    except Exception as e:
        logger.error(f"Error loading dashboard: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return f"Error loading dashboard: {str(e)}", 500

@app.route('/api/analyze', methods=['POST'])
def analyze_image():
    """Analyze uploaded image or process text-only report"""
    try:
        # Get additional data first - ensure we get location from map
        location = request.form.get('location', '').strip()
        latitude = request.form.get('latitude', None)
        longitude = request.form.get('longitude', None)
        notes = request.form.get('notes', '').strip()
        language = request.form.get('language', 'en')
        
        # Log received data for debugging
        logger.info(f"=== Received form data ===")
        logger.info(f"  - location: {location[:100] if location else 'EMPTY'}...")
        logger.info(f"  - latitude: {latitude}")
        logger.info(f"  - longitude: {longitude}")
        logger.info(f"  - notes: {notes[:100] if notes else 'EMPTY'}...")
        logger.info(f"  - language: {language}")
        logger.info(f"  - has image: {'image' in request.files}")
        
        # Check if image is provided
        has_image = False
        file = None
        image = None
        img_str = None
        classifications = []
        caption = ''
        analysis = {'summary': 'No image provided', 'total_objects': 0, 'high_confidence': [], 'moderate_confidence': [], 'low_confidence': [], 'people': [], 'tools': [], 'objects': []}
        
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '':
                has_image = True
                
                if not allowed_file(file.filename):
                    return jsonify({'error': 'Invalid file type'}), 400
                
                # Read and process image
                image_bytes = file.read()
                image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
                
                # Perform classification
                logger.info("Starting image classification...")
                classifications = classify_image(image)
                logger.info(f"Classification result: {len(classifications)} objects detected")
                if classifications:
                    logger.info(f"Top classification: {classifications[0]}")
                    # Log department-related classifications
                    dept_related = [c for c in classifications if c.get('department_relevance', False)]
                    if dept_related:
                        logger.info(f"Found {len(dept_related)} department-related classifications")
                        for cls in dept_related[:3]:
                            depts = cls.get('related_departments', [])
                            logger.info(f"  - {cls.get('class')}: {depts}")
                
                # Generate caption
                logger.info("Generating caption...")
                caption = generate_caption(image, language)
                logger.info(f"Caption generated: {caption[:100] if caption else 'None'}...")
                
                # Analyze classes
                analysis = analyze_classes(classifications)
                logger.info(f"Analysis completed: {analysis.get('summary', 'No summary')}")
                
                # Extract department tags from classifications
                department_tags_from_image = map_classifications_to_departments(classifications)
                if department_tags_from_image:
                    logger.info(f"Department tags from image: {[d['department'] for d in department_tags_from_image[:3]]}")
                
                # Convert image to base64 for display
                buffered = io.BytesIO()
                image.save(buffered, format="JPEG")
                img_str = base64.b64encode(buffered.getvalue()).decode()
        
        # Validate that we have either image or notes
        if not has_image and not notes.strip():
            return jsonify({'error': 'Please provide either an image or notes to submit a report'}), 400
        
        # Analyze text if provided (for text-only reports or to enhance image analysis)
        text_analysis = {
            'total_objects': 0,
            'high_confidence': [],
            'moderate_confidence': [],
            'low_confidence': [],
            'people': [],
            'tools': [],
            'objects': [],
            'keywords': [],
            'entities': [],
            'summary': 'No text analysis'
        }
        if notes.strip():
            text_analysis = analyze_text(notes, language)
            # If no image, use text analysis as the main classification
            if not has_image:
                classifications = [
                    {
                        'class': item['class'],
                        'confidence': item['confidence']
                    }
                    for item in text_analysis.get('classifications', [])
                ]
                analysis = {
                    'summary': text_analysis.get('summary', 'Text analysis completed'),
                    'total_objects': text_analysis.get('total_objects', 0),
                    'high_confidence': text_analysis.get('high_confidence', []),
                    'moderate_confidence': text_analysis.get('moderate_confidence', []),
                    'low_confidence': text_analysis.get('low_confidence', []),
                    'people': text_analysis.get('people', []),
                    'tools': text_analysis.get('tools', []),
                    'objects': text_analysis.get('objects', []),
                    'keywords': text_analysis.get('keywords', []),
                    'entities': text_analysis.get('entities', [])
                }
        
        # Convert lat/long to float if provided
        if latitude:
            try:
                latitude = float(latitude)
            except (ValueError, TypeError):
                latitude = None
        if longitude:
            try:
                longitude = float(longitude)
            except (ValueError, TypeError):
                longitude = None
        
        # Extract department tags from image classifications (if available)
        department_tags_from_image = []
        if classifications:
            department_tags_from_image = map_classifications_to_departments(classifications)
            if department_tags_from_image:
                logger.info(f"Department tags from image classifications: {[d['department'] for d in department_tags_from_image[:3]]}")
        
        # AI Department Suggestion (analyzes image + user notes, or notes only)
        # Automatically determine department - no user selection needed
        try:
            # Prepare caption and classifications for department suggestion
            caption_for_suggestion = caption if has_image else ''
            classifications_for_suggestion = classifications if has_image else None
            
            # Log what we're sending to suggest_department
            logger.info(f"Calling suggest_department with:")
            logger.info(f"  - has_image: {has_image}")
            logger.info(f"  - caption: {caption_for_suggestion[:100] if caption_for_suggestion else 'None'}...")
            logger.info(f"  - classifications count: {len(classifications) if classifications else 0}")
            if classifications:
                logger.info(f"  - top classifications: {[c.get('class', 'unknown') for c in classifications[:5]]}")
            logger.info(f"  - notes: {notes[:100] if notes else 'None'}...")
            logger.info(f"  - language: {language}")
            if department_tags_from_image:
                logger.info(f"  - department tags from image: {[d['department'] for d in department_tags_from_image[:3]]}")
            
            suggested_dept, confidence, matched_keywords = suggest_department(
                caption_for_suggestion, 
                classifications_for_suggestion, 
                notes, 
                language
            )
            
            # If we have department tags from image and they match the suggestion, boost confidence
            if department_tags_from_image and suggested_dept:
                top_dept_tag = department_tags_from_image[0]
                if top_dept_tag['department'] == suggested_dept:
                    # Boost confidence if image classification agrees with keyword matching
                    confidence = min(100, confidence + 5)
                    logger.info(f"Boosted confidence to {confidence}% due to image classification agreement")
            
            # If keyword matching didn't find a department but image classification did, use it
            if not suggested_dept and department_tags_from_image:
                suggested_dept = department_tags_from_image[0]['department']
                confidence = min(95, int(department_tags_from_image[0]['confidence']))
                matched_keywords = [e['class'] for e in department_tags_from_image[0].get('evidence', [])[:3]]
                logger.info(f"Using department from image classification: {suggested_dept} (confidence: {confidence}%)")
            
            logger.info(f"Department suggestion result: {suggested_dept} (confidence: {confidence}%)")
            logger.info(f"Matched keywords: {matched_keywords}")
            
            # If no department suggested and we have image, try harder
            if not suggested_dept and has_image:
                logger.warning("No department suggested from image, trying with more lenient matching...")
                # Try again with just caption if classifications didn't help
                if caption:
                    suggested_dept, confidence, matched_keywords = suggest_department(
                        caption, 
                        None,  # Try without classifications
                        notes, 
                        language
                    )
                    logger.info(f"Retry result: {suggested_dept} (confidence: {confidence}%)")
        except Exception as e:
            logger.error(f"Error in department suggestion: {str(e)}")
            import traceback
            logger.error(traceback.format_exc())
            suggested_dept = None
            confidence = 0
            matched_keywords = []
        
        # Use AI-suggested department as the assigned department (store display name)
        assigned_department = CATEGORY_NAMES.get(suggested_dept, suggested_dept) if suggested_dept else None
        
        # Log if no department was assigned
        if not assigned_department:
            logger.warning("No department was assigned - this may indicate an issue with keyword matching")
            logger.warning(f"Debug info - has_image: {has_image}, caption: {caption[:50] if caption else 'None'}, notes: {notes[:50] if notes else 'None'}")
        
        # Ensure location is set - use coordinates if location text is empty
        final_location = location
        if not final_location and latitude and longitude:
            final_location = f"{latitude}, {longitude}"
            logger.info(f"Location was empty, using coordinates: {final_location}")
        
        # Prepare response
        result = {
            'success': True,
            'has_image': has_image,
            'image': f"data:image/jpeg;base64,{img_str}" if img_str else None,
            'classifications': classifications,
            'caption': caption if caption else (notes[:100] + '...' if len(notes) > 100 else notes) if notes else 'Text-only report',
            'analysis': analysis,
            'text_analysis': text_analysis,  # Add text analysis results
            'location': final_location,  # Use final_location which includes coordinates if needed
            'latitude': latitude,
            'longitude': longitude,
            'notes': notes,
            'department': assigned_department,  # Display name for user-facing output
            'suggested_department': CATEGORY_NAMES.get(suggested_dept, suggested_dept) if suggested_dept else None,
            'suggestion_confidence': confidence,
            'matched_keywords': matched_keywords,
            'department_tags': department_tags_from_image,  # Department classifications from image
            'auto_assigned': True,  # Flag to indicate automatic assignment
            'timestamp': datetime.now().isoformat(),
            'language': language
        }
        
        # Log final result
        logger.info(f"=== Final result ===")
        logger.info(f"  - department: {assigned_department}")
        logger.info(f"  - location: {final_location}")
        logger.info(f"  - latitude: {latitude}, longitude: {longitude}")
        
        # Save to database
        try:
            # Ensure database is initialized
            db.create_all()
            
            # Use final_location which includes coordinates if location text is empty
            # final_location is defined in result preparation above
            report_location = result.get('location', location)  # Get from result dict
            if not report_location and latitude and longitude:
                report_location = f"{latitude}, {longitude}"
            
            report = Report(
                image_data=f"data:image/jpeg;base64,{img_str}" if img_str else "",
                classifications=json.dumps(classifications) if classifications else None,
                caption=caption if caption else (notes[:200] if notes else 'Text-only report'),
                analysis_summary=analysis.get('summary', ''),
                location=report_location,  # Use report_location which ensures we have a value
                latitude=latitude,
                longitude=longitude,
                notes=notes,
                department=assigned_department,  # Display name stored in DB
                suggested_department=CATEGORY_NAMES.get(suggested_dept, suggested_dept) if suggested_dept else None,
                suggestion_confidence=confidence if confidence else None,
                matched_keywords=json.dumps(matched_keywords) if matched_keywords else None,
                status='pending',
                language=language
            )
            db.session.add(report)
            db.session.commit()
            result['report_id'] = report.id
            logger.info(f"Report saved successfully with ID: {report.id} (has_image: {has_image})")
        except Exception as e:
            logger.error(f"Error saving report to database: {str(e)}")
            import traceback
            logger.error(traceback.format_exc())
            # Rollback on error
            db.session.rollback()
            # Continue even if database save fails, but log the error
            result['save_error'] = str(e)
        
        return jsonify(result)
    
    except Exception as e:
        logger.error(f"Analysis error: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports', methods=['GET'])
def get_reports():
    """Get all reports with optional filtering"""
    try:
        # Migrate database if needed
        try:
            migrate_database()
        except Exception as e:
            logger.warning(f"Migration check failed: {str(e)}")
        
        # Ensure database is initialized
        db.create_all()
        
        status_filter = request.args.get('status', None)
        department_filter = request.args.get('department', None)
        search_query = request.args.get('search', '').lower()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        
        query = Report.query
        
        # Filter by status
        if status_filter and status_filter != 'all':
            query = query.filter(Report.status == status_filter)
        
        # Filter by department
        if department_filter and department_filter != 'all':
            query = query.filter(Report.department == department_filter)
        
        # Search in location, notes, and caption
        if search_query:
            try:
                query = query.filter(
                    db.or_(
                        Report.location.contains(search_query),
                        Report.notes.contains(search_query),
                        Report.caption.contains(search_query)
                    )
                )
            except Exception as e:
                logger.warning(f"Search filter error: {str(e)}, continuing without search")
        
        # Order by most recent first
        query = query.order_by(desc(Report.created_at))
        
        # Pagination
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        reports = pagination.items
        
        # Safely convert reports to dict
        reports_list = []
        for report in reports:
            try:
                reports_list.append(report.to_dict())
            except Exception as e:
                logger.error(f"Error converting report {report.id} to dict: {str(e)}")
                continue
        
        return jsonify({
            'success': True,
            'reports': reports_list,
            'total': pagination.total or 0,
            'page': page,
            'per_page': per_page,
            'pages': pagination.pages or 1
        })
    except Exception as e:
        logger.error(f"Error fetching reports: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return jsonify({
            'success': False,
            'error': str(e),
            'reports': [],
            'total': 0,
            'page': 1,
            'per_page': 20,
            'pages': 1
        }), 500

@app.route('/api/reports/<int:report_id>', methods=['GET'])
def get_report(report_id):
    """Get a single report by ID"""
    try:
        report = Report.query.get_or_404(report_id)
        return jsonify({'success': True, 'report': report.to_dict()})
    except Exception as e:
        logger.error(f"Error fetching report: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports/<int:report_id>/status', methods=['PUT'])
def update_report_status(report_id):
    """Update report status"""
    try:
        report = Report.query.get_or_404(report_id)
        data = request.get_json()
        new_status = data.get('status')
        
        if new_status not in ['pending', 'reviewed', 'resolved', 'archived']:
            return jsonify({'error': 'Invalid status'}), 400
        
        report.status = new_status
        db.session.commit()
        
        return jsonify({'success': True, 'report': report.to_dict()})
    except Exception as e:
        logger.error(f"Error updating report status: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports/<int:report_id>', methods=['DELETE'])
def delete_report(report_id):
    """Delete a report"""
    try:
        report = Report.query.get_or_404(report_id)
        db.session.delete(report)
        db.session.commit()
        return jsonify({'success': True, 'message': 'Report deleted'})
    except Exception as e:
        logger.error(f"Error deleting report: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get dashboard statistics"""
    try:
        # Migrate database if needed
        try:
            migrate_database()
        except Exception as e:
            logger.warning(f"Migration check failed: {str(e)}")
        
        # Ensure database is initialized
        db.create_all()
        
        total_reports = Report.query.count()
        pending = Report.query.filter_by(status='pending').count()
        reviewed = Report.query.filter_by(status='reviewed').count()
        resolved = Report.query.filter_by(status='resolved').count()
        archived = Report.query.filter_by(status='archived').count()
        
        return jsonify({
            'success': True,
            'stats': {
                'total': total_reports or 0,
                'pending': pending or 0,
                'reviewed': reviewed or 0,
                'resolved': resolved or 0,
                'archived': archived or 0
            }
        })
    except Exception as e:
        logger.error(f"Error fetching stats: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return jsonify({
            'success': False,
            'error': str(e),
            'stats': {
                'total': 0,
                'pending': 0,
                'reviewed': 0,
                'resolved': 0,
                'archived': 0
            }
        }), 500

@app.route('/api/keywords', methods=['GET'])
def get_keywords():
    """Get all department keywords in structured JSON format"""
    return jsonify({
        'success': True,
        'keywords': DEPARTMENT_KEYWORDS,
        'description': 'Department keywords for AI-based department suggestion',
        'languages': ['ar', 'ar-eg', 'en'],
        'departments': list(CATEGORY_NAMES.values())
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        # Test database connection
        db.create_all()
        report_count = Report.query.count()
        return jsonify({
            'status': 'healthy', 
            'models_loaded': classification_model is not None,
            'database_connected': True,
            'total_reports': report_count
        })
    except Exception as e:
        logger.error(f"Health check error: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return jsonify({
            'status': 'error',
            'error': str(e),
            'database_connected': False
        }), 500

def migrate_database():
    """Migrate database schema if needed"""
    try:
        from sqlalchemy import inspect, text
        
        # Check if report table exists
        inspector = inspect(db.engine)
        tables = inspector.get_table_names()
        
        if 'report' not in tables:
            logger.info("Report table does not exist, creating all tables...")
            db.create_all()
            return
        
        columns = [col['name'] for col in inspector.get_columns('report')]
        
        # Check if latitude and longitude columns exist
        needs_migration = 'latitude' not in columns or 'longitude' not in columns
        
        if needs_migration:
            logger.info("Database migration needed - adding latitude and longitude columns")
            with db.engine.begin() as conn:
                # Add latitude column if it doesn't exist
                if 'latitude' not in columns:
                    try:
                        conn.execute(text('ALTER TABLE report ADD COLUMN latitude REAL'))
                        logger.info("Added latitude column")
                    except Exception as e:
                        logger.warning(f"Could not add latitude column: {str(e)}")
                
                # Add longitude column if it doesn't exist
                if 'longitude' not in columns:
                    try:
                        conn.execute(text('ALTER TABLE report ADD COLUMN longitude REAL'))
                        logger.info("Added longitude column")
                    except Exception as e:
                        logger.warning(f"Could not add longitude column: {str(e)}")
            
            logger.info("Database migration completed")
        else:
            logger.info("Database schema is up to date")
    except Exception as e:
        logger.error(f"Error during database migration: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())




@app.route('/api/classify', methods=['POST'])
def classify_report():
    try:
        data = request.get_json(silent=True) or {}

        image_url = data.get("image_url")
        description = data.get("description", "")

        image = None
        classifications = []
        caption = ""

        # تحميل الصورة من الرابط
        if image_url:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(image_url, headers=headers)
            response.raise_for_status()
            image = Image.open(io.BytesIO(response.content)).convert("RGB")
            classifications = classify_image(image)
            caption = generate_caption(image)

        # تحديد القسم باستخدام AI
        dept, confidence, keywords = suggest_department(
            caption,
            classifications,
            description,
            "ar-eg"
        )

        result = {
            "category": CATEGORY_NAMES.get(dept, dept) if dept else None,
            "confidence": round(confidence / 100, 2),
            "matched_keywords": keywords
        }

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500



if __name__ == '__main__':
    # Initialize database
    with app.app_context():
        # Try to migrate first, then create all tables
        try:
            migrate_database()
        except Exception as e:
            logger.warning(f"Migration check failed: {str(e)}")
        
        db.create_all()
        logger.info("Database initialized")
    
    # Load models on startup
    try:
        load_models()
    except Exception as e:
        logger.warning(f"Models not loaded on startup: {str(e)}")
        logger.info("Models will be loaded on first request")
    
    port = int(os.environ.get("PORT", 5001))
    app.run(host="0.0.0.0", port=port)
