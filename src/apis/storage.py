import io

from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, File, UploadFile, Depends
from fastapi.responses import JSONResponse
from starlette.responses import RedirectResponse

from src.ioc.containers import ApplicationContainer
from src.util.file_manager import MinIOFileManager

router = APIRouter(tags=["STORAGE"])


class FileAPI:

    @staticmethod
    @router.post("/upload")
    @inject
    async def file_upload(
            file: UploadFile = File(...),
            file_manager: MinIOFileManager = Depends(Provide[ApplicationContainer.file_storage])
    ):
        file_content = await file.read()  # 파일을 읽어들여서 메모리에 두기

        file_manager.upload(
            bucket_name="fastapi",  # 임의로 지정
            saved_file_name=file.filename,
            upload_file=io.BytesIO(file_content),
            content_type=file.content_type
        )

        return JSONResponse(content={"message": "File uploaded successfully"})

    @staticmethod
    @router.get("/download")
    @inject
    async def file_download(
            file_manager: MinIOFileManager = Depends(Provide[ApplicationContainer.file_storage])
    ):


        result = file_manager.public_access_url(
            bucket_name="fastapi",  # 임의로 지정
            file_name="image.jpg"
        )

        return JSONResponse(content={"url": result})
