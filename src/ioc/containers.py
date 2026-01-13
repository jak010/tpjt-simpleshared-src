from dependency_injector import containers, providers


class AdapterContainer(containers.DeclarativeContainer):
    from adapter.minio import MinIOFileStore

    endpoint: str = providers.Dependency()
    access_key: str = providers.Dependency()
    secret_key: str = providers.Dependency()
    secure: bool = providers.Dependency()

    minio_file_store = providers.Singleton(MinIOFileStore,
                                           endpoint=endpoint,
                                           access_key=access_key,
                                           secret_key=secret_key,
                                           secure=secure
                                           )
