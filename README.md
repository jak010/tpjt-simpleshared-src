# Project

## INTRO

- uv + fastapi + minio 조합의 파일 업로드 코드

## Dependencies

- UV
- python3.14

## Package

- uv add "[LIB_NAME]"
- uv remove "[LIB_NAME]"
- uv update "[LIB_NAME]"

## Execute

- uv run uvicorn src.main:Application --factory

# Enviornment

##  ENV
- `.env`
    ```shell
    # BASE
    PROFILE=dev
    
    # MINIO
    MINIO_ENDPOINT=localhost:9000
    MINIO_ACCESS_KEY=minioadmin
    MINIO_SECRET_KEY=minioadmin
    ```
