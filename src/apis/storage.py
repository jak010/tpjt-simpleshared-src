import io

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, File, UploadFile, Depends
from fastapi.responses import JSONResponse

from src.ioc.containers import ApplicationContainer
from src.util.file_manager import MinIOFileManager

router = APIRouter(
    tags=["STORAGE"]
)


class FileUploadAPI:

    @staticmethod
    @router.post("/upload")
    @inject
    async def file_upload(
            file: UploadFile = File(...),
            file_manager: MinIOFileManager = Depends(Provide[ApplicationContainer.file_storage])
    ):
        file_content = await file.read()

        # (from service)
        file_manager.upload(
            bucket_name="fastapi",  # random
            saved_file_name=file.filename,
            upload_file=io.BytesIO(file_content),
            content_type=file.content_type
        )

        return JSONResponse(content={"message": "File uploaded successfully"})
