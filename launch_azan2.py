import subprocess
import time
url = '/home/ahmedpi1/Desktop/Azan/ModernPrayerDashboard7.html'

# في كود البايثون، عدل السطر ليكون كالتالي:

cmd = ["luakit", "-U", url]

subprocess.Popen(cmd)
