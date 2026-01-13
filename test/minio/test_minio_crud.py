from datetime import datetime

import minio
from minio.datatypes import Object as MinioObject

MINIO_ENDPOINT = "localhost:9000"
MINIO_ACCESS_KEY = "minioadmin"
MINIO_SECRET_KEY = "minioadmin"
MINIO_SECURE = False

minio_client = minio.Minio(
    MINIO_ENDPOINT,
    access_key=MINIO_ACCESS_KEY,
    secret_key=MINIO_SECRET_KEY,
    secure=MINIO_SECURE,
)


def test_upload_to_minio():
    """ 파일 업로드 """
    source_file = "./image.jpg"
    bucket_name = "test"

    object_name = "saved_image"
    content_type = "image/jpeg"  # NOTE, content_type을 명시해야지 minIO에서 Preview 가능

    if minio_client.bucket_exists(bucket_name):
        minio_client.fput_object(bucket_name, object_name, source_file, content_type=content_type)
    else:
        minio_client.make_bucket(bucket_name)
        minio_client.fput_object(bucket_name, object_name, source_file, content_type=content_type)


def test_get_image_from_minio():
    """ 파일 다운로드 """
    source_file = f"./{datetime.now().isoformat()}.jpg"
    bucket_name = "test"
    object_name = "2026-01-13T13:54:50.936512"

    r: MinioObject = minio_client.fget_object(bucket_name, object_name, source_file)
    print(r)


def test_get_object():
    """ 객체의 정보만 가져오기 """
    object_name = "2026-01-13T13:54:50.936512"
    bucket_name = "test"

    stat: MinioObject = minio_client.stat_object(bucket_name, object_name)
    print(stat)


def test_delete_object():
    """ 객체 삭제 """
    bucket_name = "test"
    object_name = "saved_image"

    minio_client.remove_object(bucket_name, object_name)


if __name__ == '__main__':
    print("Select..")
    # test_upload_to_minio()
    # test_get_image_from_minio()
    # test_get_object()
    # test_delete_object()
