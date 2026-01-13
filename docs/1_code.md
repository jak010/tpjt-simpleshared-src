# Code

## EntryPoint

`uv`를 사용할 경우 ASGI 스펙을 좀 더 엄격하게 검증한다. [add doc](./ref/1_uv와%20ASGI.md)

- main.py
  ```python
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

  ```

### 기존 EntryPoint에서는 "async" 없이 실행해도 가능했던 이유

- 기존 패턴
  ```python
    from fastapi import FastAPI
    
    class Application:
        def __init__(self):
            self.app = FastAPI()    
    
        def __call__(self, *args, **kwargs):
            return self.app
    ```
- 위 코드는 기존에 자주 사용했던 패턴인데 uvicorn을 단독으로 사용했기에 ASGI 판별이 느슨했고 `__call__` 해석이 추측 방식으로 돌아가 실행됬다.

