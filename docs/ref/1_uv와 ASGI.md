# UV와 ASGI에 대해

- 이 노트는 프로젝트에 uv를 도입했을 때의 장점과 ASGI의 스펙에 대해 메모한 참고노트

## uv 장점

| 구분                  | 기존 (uv 미사용)                             | uv 사용 시                        | 핵심 효과               |
|---------------------|-----------------------------------------|--------------------------------|---------------------|
| **ASGI Spec 준수**    | 느슨한 callable 판별<br>스펙 위반 구조가 우연히 동작     | ASGI3 시그니처 엄격 검증<br>위반 시 즉시 실패 | 런타임 장애 → 개발 단계에서 차단 |
| **엔트리포인트 안정성**      | `__call__`/팩토리 패턴 혼재<br>서버별 해석 차이       | 단일 규칙으로 entrypoint 해석          | “로컬만 되는 코드” 제거      |
| **로컬 ↔ Prod 환경 차이** | 실행 방식·로더 차이 존재                          | 동일한 import/실행 경로               | 배포 후 장애 감소          |
| **ASGI 서버 교체 안정성**  | uvicorn OK / gunicorn·hypercorn FAIL 가능 | 서버 교체에도 동일 동작 보장               | 인프라 변경 리스크 감소       |
| **타입 추론 안정성**       | callable/반환 타입 불명확                      | 명시적 ASGI 타입만 허용                | IDE·정적 분석 정확도 향상    |
| **import 성능**       | Python 기본 import                        | Rust 기반 import 최적화             | 서버 기동 속도 개선         |
| **Cold Start**      | 컨테이너·서버 재기동 느림                          | 빠른 startup                     | 서버 재시작 비용 감소        |
| **CI / 테스트 일관성**    | 로컬·CI 실행 컨텍스트 상이                        | `uv run`으로 실행 환경 통일            | CI 신뢰도 상승           |
| **아키텍처 규율**         | 암묵적 동작 허용                               | 명시적 계약(ASGI) 강제                | 유지보수성 향상            |
| **장애 발생 시점**        | 운영 중 발견                                 | 개발 단계에서 발견                     | 장애 비용 최소화           |

# ASGI Spec

- ASGI
    - ASGI는 WSGI의 비동기 버전이다.

- ASGI 앱의 정확한 형태는 다음과 같다.
  ```python
  async def app(scope, receive, send): ...
  ```
    - scope : 요청의 메타데이터
    - revice : 서버 -> 앱 으로 이벤트를 받는 함수
    - send : 앱 -> 서버 로 이벤트를 보내는 함수

ASGI2 vs ASGI3

- ASGI2의 형태 (거의 안쓴다)
  ```python
    class App:
        def __init__(self, scope):
            ...
        async def __call__(self, receive, send):
            ...
    ```
- ASGI3의 형태 (현재 표준)
  ```python
  async def app(scope, receive, send): ...
  ```
    - FastAPI는 ASGI3만 지원한다.