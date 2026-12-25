import boto3


s3_resource = boto3.resource(
    "s3",
    endpoint_url="http://127.0.0.1:9000",
    aws_access_key_id="admin",
    aws_secret_access_key="DemoPassword123"
)


bucket = s3_resource.Bucket("demo-multiple-v1")

# Delete only if the bucket exists
if bucket.creation_date is None:
    print("Bucket does not exist, nothing to delete")
else:
    bucket.objects.all().delete()   # objects must be deleted before the bucket
    bucket.delete()
    print("Bucket deleted")
