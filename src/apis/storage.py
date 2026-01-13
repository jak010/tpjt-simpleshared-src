import io

from fastapi import APIRouter, File, UploadFile
from fastapi.responses import JSONResponse

from src.util.FileManager import FileManager

router = APIRouter(
    tags=["STORAGE"]
)


class FileUploadAPI:

    @staticmethod
    @router.post("/upload")
    async def file_upload(
            file: UploadFile = File(...),
    ):
        file_content = await file.read()

        # (from service)
        uploader: FileManager = FileManager()
        uploader.upload(
            bucket_name="fastapi", # random
            saved_file_name=file.filename,
            upload_file=io.BytesIO(file_content),
            content_type=file.content_type
        )

        return JSONResponse(content={"message": "File uploaded successfully"})
