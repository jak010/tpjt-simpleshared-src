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

        self.storage.upload(
            bucket_name=self.root_bucket,
            save_name=saved_path,
            source_file=upload_file,
            content_type=content_type
        )
