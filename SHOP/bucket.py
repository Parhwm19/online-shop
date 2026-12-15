import boto3
from django.conf import settings


class Bucket:
    """ CDN Bucket Manager

    __init__ Creates Connection

    Note:
        None of These Methods Are Async
    """

    def __init__(self):
        session = boto3.session.Session()
        self.connection = session.client(
            service_name = settings.AWS_SERVICE_NAME,
            aws_access_key_id = settings.AWS_ACCESS_KEY_ID,
            aws_secret_access_key = settings.AWS_SECRET_ACCESS_KEY,
            endpoint_url = settings.AWS_S3_ENDPOINT_URL,
        )

    def get_objects(self):
        results = self.connection.list_objects_v2(Bucket=settings.AWS_BUCKET_NAME)
        if results['KeyCount']:
            return results['Contents']
        return None

    def delete_object(self, key):
        self.connection.delete_object(Bucket=settings.AWS_BUCKET_NAME, Key=key)

    def download_obj(self, key):
        with open(settings.AWS_LOCAL_STORAGE + key, 'wb' ) as f:
            self.connection.download_fileobj(Bucket=settings.AWS_BUCKET_NAME, Key=key, Fileobj=f)

bucket = Bucket()

