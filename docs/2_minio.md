# MiniO

## Client Installation

- MAC
    ```shell
    $ brew install minio/stable/mc
    ```

# POLICY 

## alias 설정 확인하기

```shell
$ mc alias list
local
  URL       : http://localhost:9000
  AccessKey : minioadmin
  SecretKey : minioadmin
  API       : s3v4
  Path      : auto
  Src       : /Users/.../.mc/config.json
```

## Private <> Public 전환하기

- "local"은 alias에서 확인, "dev"는 root bucket

- private -> public으로 정책 설정하기
    ```shell
    $ mc anonymous set download local/dev
    ```
- public -> private 으로 정책 설정하기
    ```shell
    $ mc anonymous set none local/dev
    ```

# Etc

- 로컬 기준 URI로 접근하기
    - http://127.0.0.1:9001/dev/fastapi/image.jpg