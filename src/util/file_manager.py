from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from adapter.minio import MinIOClient


class AbstractFileStorage:
    def upload(self, bucket_name, saved_file_name, upload_file, content_type):
        raise NotImplementedError

class MinIOFileManager(AbstractFileStorage):

    def __init__(self,
                 env: str,
                 storage: MinIOClient
                 ):
        self.root_bucket = env
        self.storage = storage

    def upload(self, bucket_name, saved_file_name, upload_file, content_type):
        saved_path = f"/{bucket_name}/{saved_file_name}"

        self.storage.put(
            bucket_name=self.root_bucket,
            save_name=saved_path,
            source_file=upload_file,
            content_type=content_type
        )

    def download(self, bucket_name, saved_file_name):
        saved_path = f"/{bucket_name}/{saved_file_name}"

        presigned_url = self.storage.get(
            bucket_name=self.root_bucket,
            object_name=saved_path
        )
        return presigned_url

    def public_access_url(self, bucket_name, file_name):
        return f"http://127.0.0.1:9000/{self.root_bucket}/{bucket_name}/{file_name}"