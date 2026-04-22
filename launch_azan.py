from datetime import datetime
import webview

file_path = '/home/ahmedpi1/Desktop/Azan/ModernPrayerDashboard6.html'
log_path = '/home/ahmedpi1/Desktop/Azan/attendance.txt'

timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
with open(log_path, 'a', encoding='utf-8') as log_file:
    log_file.write(f'{timestamp}\n')

webview.create_window(
    'Prayer Dashboard',
    file_path,
    fullscreen=True
)
webview.start()
