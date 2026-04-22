import sys
import os
# إعدادات خاصة لأجهزة راسبيري باي الضعيفة لتقليل استهلاك الموارد
# تعطيل تسريع الجرافيك وتقليل خيوط المعالجة لتناسب المعالج أحادي النواة
os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = "--disable-gpu --disable-software-rasterizer --num-raster-threads=1 --disable-dev-shm-usage"

from PyQt5.QtCore import QUrl, Qt
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEngineSettings

# دالة لتشغيل البرنامج
def run_dashboard():
    # إنشاء تطبيق Qt
    app = QApplication(sys.argv)
    
    # إنشاء نافذة رئيسية
    window = QMainWindow()
    
    # إعداد المتصفح بداخل النافذة
    browser = QWebEngineView()
    
    # تحسين الإعدادات لتناسب الجهاز الضعيف
    settings = browser.settings()
    settings.setAttribute(QWebEngineSettings.ShowScrollBars, False) # إخفاء أشرطة التمرير
    settings.setAttribute(QWebEngineSettings.LocalStorageEnabled, True)
    
    # تحديد مسار الملف
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "ModernPrayerDashboard4.html")
    
    # التأكد من وجود الملف
    if not os.path.exists(file_path):
        print(f"Error: File not found at {file_path}")
        return

    # تحميل الملف في المتصفح
    browser.setUrl(QUrl.fromLocalFile(file_path))
    
    # وضع المتصفح كعنصر أساسي في النافذة
    window.setCentralWidget(browser)
    
    # جعل النافذة بدون إطار (لضمان اختفاء شريط العنوان تماماً)
    window.setWindowFlags(Qt.FramelessWindowHint)
    
    # تفعيل وضع ملء الشاشة (Fullscreen)
    window.showFullScreen()
    
    # تشغيل التطبيق
    sys.exit(app.exec_())

if __name__ == "__main__":
    # ملاحظة: إذا وجدت الجهاز لا يزال ثقيلاً، يفضل إغلاق أي برامج أخرى 
    # أو استخدام متصفح kweb المخصص للأجهزة القديمة مباشرة من نظام التشغيل
    run_dashboard()
