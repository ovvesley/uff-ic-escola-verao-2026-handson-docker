# Rodando de forma interativa:
```sh
docker run \
    --rm \
    -v ./test-00:/app  \
    -it \
    -w /app \
    python:3.14-slim-bookworm \
    bash
```

# Rodando direto o script:
```sh
docker run \
    --rm \
    -v ./test-00:/app  \
    -w /app \
    python:3.14-slim-bookworm \
    python main_heapq.py
```


