from s3_utils import s3Utils
from pathlib import Path


s3_utils = s3Utils()
s3 = s3_utils.create_s3_client()

bucket = "demo-bucket7"

buckets = [b["Name"] for b in s3.list_buckets()["Buckets"]]
if bucket not in buckets:
    s3.create_bucket(Bucket=bucket)

file_path = Path(__file__).parent / "bruteForce_Logs.log"
key = "bruteForce_Logs.log"

s3.upload_file(Filename=file_path,Bucket=bucket,Key=key)
  

print("File uploaded successfully")
