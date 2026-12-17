import os
import boto3
import botocore
import io
from utils.utils import _CUSTOM_PRINT_FUNC

class S3Handler:
    def __init__(self, bucket_name: str, region_name: str = 'us-east-1'):
        aws_key = os.environ.get('AWS_ACCESS_KEY_ID')
        aws_secret = os.environ.get('AWS_SECRET_ACCESS_KEY')
        if aws_key and aws_secret:
            self.__s3_client = boto3.client(
                's3',
                region_name=region_name,
                aws_access_key_id=aws_key,
                aws_secret_access_key=aws_secret,
            )
        else:
            self.__s3_client = boto3.client('s3', region_name=region_name)
        self.__bucket_name = bucket_name
        self.__s3_region = region_name

    def generate_presigned_url(self, object_key: str, expiry_seconds: int = 3600) -> str:
        """Generate a pre-signed URL so a private S3 object can be viewed in a browser."""
        try:
            return self.__s3_client.generate_presigned_url(
                'get_object',
                Params={'Bucket': self.__bucket_name, 'Key': object_key},
                ExpiresIn=expiry_seconds,
            )
        except Exception as e:
            _CUSTOM_PRINT_FUNC(f"❌ Error generating presigned URL: {type(e).__name__}")
            return self.get_s3_url(object_key)

    def upload_bytes(self, data: bytes, object_name: str) -> str:
        """Upload raw bytes to S3. Returns a 1-hour presigned URL so it can be displayed in browser."""
        try:
            self.__s3_client.upload_fileobj(
                io.BytesIO(data),
                self.__bucket_name,
                object_name,
                ExtraArgs={'ContentType': 'image/jpeg'},
            )
            _CUSTOM_PRINT_FUNC(f"Uploaded bytes to {self.__bucket_name}/{object_name}.")
            return self.generate_presigned_url(object_name, expiry_seconds=3600)
        except botocore.exceptions.NoCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ AWS credentials not found.")
            return None
        except botocore.exceptions.ClientError as e:
            _CUSTOM_PRINT_FUNC(f"❌ AWS Client Error: {type(e).__name__}")
            return None
        except Exception as e:
            _CUSTOM_PRINT_FUNC(f"❌ Error uploading bytes: {type(e).__name__}")
            return None

    def upload_file(self, file_path: str, object_name: str) -> None:
        try:
            with open(file_path, 'rb') as file:            
                self.__s3_client.upload_fileobj(io.BytesIO(file.read()), self.__bucket_name, object_name)
                _CUSTOM_PRINT_FUNC(f"File {file_path} uploaded to {self.__bucket_name}/{object_name}.")
        except botocore.exceptions.NoCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ AWS credentials not found. Run 'aws configure'.")
        except botocore.exceptions.PartialCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ Incomplete AWS credentials.")
        except botocore.exceptions.ClientError as e:
            _CUSTOM_PRINT_FUNC(f"❌ AWS Client Error: {type(e).__name__}")
        except FileNotFoundError:
            _CUSTOM_PRINT_FUNC("❌ Local file not found. Check FILE_PATH.")

    def get_s3_url(self, object_key: str) -> str:
        try:
            return f"https://{self.__bucket_name}.s3.{self.__s3_region}.amazonaws.com/{object_key}"
        except Exception as e:
            _CUSTOM_PRINT_FUNC(f"❌ Error generating S3 URL: {type(e).__name__}")
            return None
        
    def download_file(self, object_key: str, download_path: str) -> None:
        try:
            self.__s3_client.download_file(self.__bucket_name, object_key, download_path)
            _CUSTOM_PRINT_FUNC(f"File {object_key} downloaded to {download_path}.")
        except botocore.exceptions.NoCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ AWS credentials not found. Run 'aws configure'.")
        except botocore.exceptions.PartialCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ Incomplete AWS credentials.")
        except botocore.exceptions.ClientError as e:
            _CUSTOM_PRINT_FUNC(f"❌ AWS Client Error: {type(e).__name__}")
        except FileNotFoundError:
            _CUSTOM_PRINT_FUNC("❌ Local file not found. Check FILE_PATH.")
        except Exception as e:
            _CUSTOM_PRINT_FUNC(f"❌ Error downloading file: {type(e).__name__}")

    def download_last_x_images(self, prefix: str, x: int) -> None:
        try:
            response = self.__s3_client.list_objects_v2(Bucket=self.__bucket_name, Prefix=prefix)
            if 'Contents' in response:
                objects = sorted(response['Contents'], key=lambda obj: obj['LastModified'], reverse=True)[:x]
                for obj in objects:
                    object_key = obj['Key']
                    download_path = f"downloaded_{object_key.split('/')[-1]}"
                    self.download_file(object_key, download_path)
            else:
                _CUSTOM_PRINT_FUNC("❌ No objects found with the specified prefix.")
        except botocore.exceptions.NoCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ AWS credentials not found. Run 'aws configure'.")
        except botocore.exceptions.PartialCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ Incomplete AWS credentials.")
        except botocore.exceptions.ClientError as e:
            _CUSTOM_PRINT_FUNC(f"❌ AWS Client Error: {type(e).__name__}")
        except Exception as e:
            _CUSTOM_PRINT_FUNC(f"❌ Error downloading last {x} images: {type(e).__name__}")
    
    def list_objects(self, prefix: str = None) -> list:
        """
        Return a list of all objects in the bucket (optionally filtered by prefix).
        Each entry: { key, size_kb, last_modified (ISO string), url }
        """
        try:
            kwargs = {'Bucket': self.__bucket_name}
            if prefix:
                kwargs['Prefix'] = prefix
            results = []
            paginator = self.__s3_client.get_paginator('list_objects_v2')
            for page in paginator.paginate(**kwargs):
                for obj in page.get('Contents', []):
                    results.append({
                        'key':           obj['Key'],
                        'size_kb':       round(obj['Size'] / 1024, 1),
                        'last_modified': obj['LastModified'].isoformat(),
                        'url':           self.generate_presigned_url(obj['Key'], expiry_seconds=3600),
                    })
            return results
        except botocore.exceptions.NoCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ AWS credentials not found.")
            return []
        except botocore.exceptions.ClientError as e:
            _CUSTOM_PRINT_FUNC(f"❌ AWS Client Error: {type(e).__name__}")
            return []
        except Exception as e:
            _CUSTOM_PRINT_FUNC(f"❌ Error listing objects: {type(e).__name__}")
            return []

    def get_num_of_files(self, prefix: str = None) -> int:
        try:
            if prefix is not None:
                response = self.__s3_client.list_objects_v2(Bucket=self.__bucket_name, Prefix=prefix)
            else:
                response = self.__s3_client.list_objects_v2(Bucket=self.__bucket_name)

            if 'Contents' in response:
                return len(response['Contents'])
            else:
                _CUSTOM_PRINT_FUNC("❌ No objects found.")
                return 0
        except botocore.exceptions.NoCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ AWS credentials not found. Run 'aws configure'.")
            return 0
        except botocore.exceptions.PartialCredentialsError:
            _CUSTOM_PRINT_FUNC("❌ Incomplete AWS credentials.")
            return 0
        except botocore.exceptions.ClientError as e:
            _CUSTOM_PRINT_FUNC(f"❌ AWS Client Error: {type(e).__name__}")
            return 0
        except Exception as e:
            _CUSTOM_PRINT_FUNC(f"❌ Error getting number of files: {type(e).__name__}")
            return 0