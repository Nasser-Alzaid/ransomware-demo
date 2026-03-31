import boto3
import os

s3 = boto3.client('s3')

bucket_name = "ransomware-backup-demo"
folder = "data"

for file_name in os.listdir(folder):
    file_path = os.path.join(folder, file_name)

    if os.path.isfile(file_path):
        s3.upload_file(file_path, bucket_name, file_name)
        print(f"Uploaded {file_name}")

print("Backup to S3 completed.")