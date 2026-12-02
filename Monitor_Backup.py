import os
import shutil
from datetime import datetime
import psutil

# THRESHOLDS
CPU_LIMIT = 80.0
RAM_LIMIT = 80.0
DISK_LIMIT = 85.0

# FOULLDERS
SOURCE_FOLDER = "Important_Data"
BACKUP_FOLDER = "Backup"
LOG_FILE = "system_alerts.log"

# CHECK SYSTEM HEALTH
CPU_USAGE = psutil.cpu_percent(interval=1)
RAM_USAGE = psutil.virtual_memory().percent
DISK_USAGE = psutil.disk_usage("C:\\").percent

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
status_report = f"[{timestamp}] CPU: {CPU_USAGE}% | RAM: {RAM_USAGE}% | Disk: {DISK_USAGE}%"
print(status_report)

# LOG WARNINNG
if CPU_USAGE > CPU_LIMIT or RAM_USAGE > RAM_LIMIT or DISK_USAGE > DISK_LIMIT :
    ALERT_MSG = f"ALERT! High resource usage detected -> {status_report}"
    print(ALERT_MSG.strip())
    with open(LOG_FILE, "a") as file:
        file.write(ALERT_MSG)
else:
    print("System health is normal!")

# TIMESTAMPED ZIP BACKUP
if os.path.exists(SOURCE_FOLDER):
    FILE_TIME = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    BACKUP_PATH = os.path.join(BACKUP_FOLDER, f"Backup_{FILE_TIME}")
    shutil.make_archive(BACKUP_PATH, "zip",SOURCE_FOLDER)
    print(f"Backup created successfully: {BACKUP_PATH}.zip")

else:
    print(f"ERROR: '{SOURCE_FOLDER}' folder not found.")