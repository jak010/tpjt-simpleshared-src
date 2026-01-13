from fastapi import FastAPI


class Application:

    def __init__(self):
        self.app = FastAPI(
            title="tpjt-simpleshared-src",
            description="tpjt-simpleshared-src",
            version="0.0.1",
        )

    async def __call__(self, *args, **kwargs):
        await self.app(*args, **kwargs)
