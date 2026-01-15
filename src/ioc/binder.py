import tomllib

from src.settings.constant import MinioSettings, ProfileSettings
from .containers import AdapterContainer, ApplicationContainer


class Binder:

    def __init__(self):
        self.toml_path = "./src/dev.toml"

        with open(self.toml_path, "rb") as f:
            toml = tomllib.load(f)
            self._profile_settings: MinioSettings = ProfileSettings.from_toml(toml)
            self._minio_settings: ProfileSettings = MinioSettings.from_toml(toml)

    def binding(self):
        container = AdapterContainer(
            endpoint=self._minio_settings.ENDPOINT,
            access_key=self._minio_settings.ACCESS_KEY,
            secret_key=self._minio_settings.SECRET_KEY,
            secure=self._minio_settings.SECURE
        )
        container.wire(packages=["src"])

        application_container = ApplicationContainer(
            env=self._profile_settings.NAME,
            storage=container.minio_client
        )
        application_container.wire(packages=["src"])
