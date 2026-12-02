# python-system-health-backup
# Automated System Health Monitor & AWS S3 Cloud Backup
A python automation script that performs:
- Real-time system monitoring: tracks live CPU, RAM, and Disk usage percentage using 'psutil'.
- Shows threshold alerts: logs timestamped warnings whenever resource usage exceeds configured limits.
- Local archiving: compresses target directories into 'zip' files using 'shutil' and 'datetime'.
- AWS S3 Cloud: securely uploads generated 'zip' files to Amazon S3 via 'boto3'

## Tech Stack
- Language: Python 3
- Libraries: 'psutil', 'boto3', 'botocore', 'os', 'shutil', 'datetime'
- Cloud services: Amazon Web Services (AWS S3 & IAM)

## Setup and Usage
pip install psutil 
pip install boto3
