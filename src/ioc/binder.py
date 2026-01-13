from .containers import AdapterContainer


def binding():
    container = AdapterContainer(
        endpoint="localhost:9000",
        access_key="minioadmin",
        secret_key="minioadmin",
        secure=False
    )
    container.wire(packages=["src"])
    return container
