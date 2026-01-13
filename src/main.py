from fastapi import FastAPI

from .apis import storage
from .ioc import binder


class Application:
    TITLE = "TPJT-SIMPLESHARED-SRC"
    DESCRIPTION = "TPJT-SIMPLESHARED-SRC"
    VERSION = "0.0.1"

    def __init__(self):
        self.app = FastAPI(
            title=self.TITLE,
            description=self.DESCRIPTION,
            version=self.VERSION
        )

    async def __call__(self, *args, **kwargs):
        binder.binding()
        self.app.include_router(storage.router)
        await self.app(*args, **kwargs)
