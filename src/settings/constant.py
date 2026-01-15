from typing import ClassVar

from pydantic_settings import BaseSettings


class ProfileSettings(BaseSettings):
    _SECTION: ClassVar[str] = "PROFILE"

    NAME: str

    @classmethod
    def from_toml(cls, data):
        return cls(**data.get(cls._SECTION))


class MinioSettings(BaseSettings):
    _SECTION: ClassVar[str] = "MINIO"

    ENDPOINT: str
    ACCESS_KEY: str
    SECRET_KEY: str
    SECURE: bool

    @classmethod
    def from_toml(cls, data):
        return cls(**data.get(cls._SECTION))
