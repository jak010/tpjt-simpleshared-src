from __future__ import annotations

from typing import TYPE_CHECKING

from dependency_injector.wiring import Provide, inject

from src.ioc.containers import AdapterContainer

if TYPE_CHECKING:
    from adapter.minio import MinIOFileStore


class FileManager:

    @inject
    def __init__(
            self,
            storage: MinIOFileStore = Provide[AdapterContainer.minio_file_store]
    ):
        self.storage = storage
        self.root_bucket = "dev"

    def upload(self, bucket_name, saved_file_name, upload_file, content_type):
        saved_path = f"/{bucket_name}/{saved_file_name}"

        self.storage.upload(
            bucket_name=self.root_bucket,
            save_name=saved_path,
            source_file=upload_file,
            content_type=content_type
        )
