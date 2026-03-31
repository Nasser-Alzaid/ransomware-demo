import boto3
import os

s3 = boto3.client('s3')

bucket_name = "ransomware-backup-demo"
restore_folder = "backup"

objects = s3.list_objects_v2(Bucket=bucket_name)

for obj in objects['Contents']:
    file_name = obj['Key']
    s3.download_file(bucket_name, file_name, os.path.join(restore_folder, file_name))
    print(f"Restored {file_name}")

print("Recovery completed.")