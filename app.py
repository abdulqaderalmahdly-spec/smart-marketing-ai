"""
تطبيق الحلول الذكية للتسويق (Smart Marketing AI)
تطبيق Flask بسيط لتوليد محتوى تسويقي ذكي باستخدام Gemini API
"""

import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import google.generativeai as genai

# تحميل متغيرات البيئة
load_dotenv()

# إنشاء تطبيق Flask
app = Flask(__name__)

# تكوين Gemini API
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if not GEMINI_API_KEY:
    print("⚠️  تحذير: لم يتم العثور على GEMINI_API_KEY في متغيرات البيئة")
else:
    genai.configure(api_key=GEMINI_API_KEY)

# نموذج Gemini المستخدم
MODEL_NAME = "gemini-2.5-flash"


def generate_marketing_content(product_name, product_description, target_audience, content_type):
    """
    توليد محتوى تسويقي ذكي باستخدام Gemini API
    
    المعاملات:
    - product_name: اسم المنتج أو الخدمة
    - product_description: وصف المنتج
    - target_audience: الجمهور المستهدف
    - content_type: نوع المحتوى (إعلان قصير، عنوان جذاب، وصف طويل)
    
    العودة:
    - محتوى تسويقي مُولَّد
    """
    try:
        # بناء الرسالة للنموذج
        prompt = f"""أنت خبير تسويق ذكي. قم بتوليد محتوى تسويقي {content_type} لـ:

المنتج/الخدمة: {product_name}
الوصف: {product_description}
الجمهور المستهدف: {target_audience}

المتطلبات:
- اجعل المحتوى جذاباً وملهماً
- استخدم لغة واضحة وسهلة الفهم
- ركز على فوائد المنتج للعميل
- اجعل المحتوى مختصراً وفعالاً

قدم المحتوى مباشرة بدون مقدمات."""

        # استدعاء Gemini API
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content(prompt)
        
        return response.text
    except Exception as e:
        return f"❌ خطأ في توليد المحتوى: {str(e)}"


@app.route('/')
def index():
    """الصفحة الرئيسية"""
    return render_template('index.html')


@app.route('/api/generate', methods=['POST'])
def generate():
    """نقطة نهاية API لتوليد المحتوى التسويقي"""
    try:
        data = request.get_json()
        
        # التحقق من المدخلات
        product_name = data.get('product_name', '').strip()
        product_description = data.get('product_description', '').strip()
        target_audience = data.get('target_audience', '').strip()
        content_type = data.get('content_type', 'إعلان قصير').strip()
        
        if not all([product_name, product_description, target_audience]):
            return jsonify({
                'success': False,
                'error': 'يرجى ملء جميع الحقول المطلوبة'
            }), 400
        
        # توليد المحتوى
        generated_content = generate_marketing_content(
            product_name,
            product_description,
            target_audience,
            content_type
        )
        
        return jsonify({
            'success': True,
            'content': generated_content
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'خطأ في الخادم: {str(e)}'
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """فحص صحة التطبيق"""
    api_status = "متصل" if GEMINI_API_KEY else "غير متصل"
    return jsonify({
        'status': 'ok',
        'message': 'التطبيق يعمل بشكل صحيح',
        'api_status': api_status
    })


if __name__ == '__main__':
    print("🚀 تطبيق الحلول الذكية للتسويق يبدأ...")
    print(f"📡 الخادم يستمع على http://0.0.0.0:5000")
    print(f"🔌 حالة Gemini API: {'متصل ✅' if GEMINI_API_KEY else 'غير متصل ❌'}")
    
    # تشغيل التطبيق
    # استخدم host='0.0.0.0' للسماح بالاتصال من أي جهاز
    app.run(host='0.0.0.0', port=5000, debug=True)
