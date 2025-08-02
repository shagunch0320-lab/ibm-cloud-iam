import ibm_boto3
from ibm_botocore.client import Config
print("hello")
cos = ibm_boto3.client(
    "s3",
    aws_access_key_id="05e146b1b71b47ddb10c35f1b4dcee92",
    aws_secret_access_key="9f793c056e73951574f248fa7082020a559f8a6f9cab172f",
    config=Config(signature_version="s3"),
    endpoint_url="https://s3.us-south.cloud-object-storage.appdomain.cloud"
)

# Generate a pre-signed URL valid for 10 minutes
html_files = ['index.html', 'contact.html', 'popularplaces.html','STATE.HTML']

for file in html_files:
    try:
        # === Generate pre-signed URL ===
        url = cos.generate_presigned_url(
            'get_object',
            Params={'Bucket': 'my-secure-bucket01', 'Key': file},
            ExpiresIn=600  # Valid for 10 minutes
        )
        print(f"✅ Access {file} at:", url)

    except Exception as e:
        print(f"❌ Error with {file}:", str(e))
