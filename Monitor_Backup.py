import os
import shutil
from datetime import datetime
import psutil
import boto3
from botocore.exceptions import NoCredentialsError, ClientError

# THRESHOLDS
CPU_LIMIT = 80.0
RAM_LIMIT = 80.0
DISK_LIMIT = 85.0

# FOULDERS
SOURCE_FOLDER = "Important_Data"
BACKUP_FOLDER = "Backup"
LOG_FILE = "system_alerts.log"
S3_BUCKET_NAME = "system-backup-2026"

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

    full_zip_path = f"{BACKUP_PATH}.zip"
    zip_filename = os.path.basename(full_zip_path)
    try:
        s3_client = boto3.client("s3")
        s3_client.upload_file(full_zip_path, S3_BUCKET_NAME, zip_filename)
        print(f"Cloud upload successful! Uploaded '{zip_filename}' to S3.")
    except NoCredentialsError:
        print("Error: AWS credentials not found. Check your .aws/credentials file.")
    except ClientError as e:
        print(f"AWS S3 upload failed: {e}")

else:
    print(f"ERROR: '{SOURCE_FOLDER}' folder not found.")