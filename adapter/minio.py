from functools import cached_property

import minio
from minio.datatypes import Object as MinioObject


class MinIOClient:
    DATA_LENGTH = -1  # unkown file size
    PART_SIZE = 5 * 1024 * 1024  # 5MB

    def __init__(self,
                 endpoint: str,
                 access_key: str,
                 secret_key: str,
                 secure: bool
                 ):
        """
        :param endpoint:
        :param access_key:
        :param secret_key:
        :param secure:
        """
        self._endpoint = endpoint
        self._access_key = access_key
        self._secret_key = secret_key
        self._secure = secure

    @cached_property
    def client(self) -> minio.Minio:
        return minio.Minio(
            self._endpoint,
            access_key=self._access_key,
            secret_key=self._secret_key,
            secure=self._secure,
        )

    def put(self, source_file, bucket_name, save_name, content_type):
        """ 파일 업로드 """
        self.client.put_object(bucket_name,
                               save_name,
                               source_file,
                               content_type=content_type,
                               length=self.DATA_LENGTH,
                               part_size=self.PART_SIZE,
                               )

    def get(self, bucket_name, object_name) -> MinioObject:
        """ 파일 다운로드 """
        try:
            return self.client.presigned_get_object(bucket_name, object_name)
        except minio.error.S3Error:
            raise Exception("Not Found")
