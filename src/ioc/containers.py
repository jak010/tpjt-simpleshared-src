from dependency_injector import containers, providers


class AdapterContainer(containers.DeclarativeContainer):
    from adapter.minio import MinIOClient

    endpoint: str = providers.Dependency()
    access_key: str = providers.Dependency()
    secret_key: str = providers.Dependency()
    secure: bool = providers.Dependency()

    minio_client = providers.Singleton(MinIOClient,
                                           endpoint=endpoint,
                                           access_key=access_key,
                                           secret_key=secret_key,
                                           secure=secure
                                           )


class ApplicationContainer(containers.DeclarativeContainer):
    from src.util.file_manager import MinIOFileManager

    env: str = providers.Dependency()
    storage: object = providers.Dependency()

    file_storage = providers.Singleton(MinIOFileManager,
                                       env=env,
                                       storage=storage
                                       )
