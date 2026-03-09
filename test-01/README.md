# agora com libs do sistema, é mais complicado

```sh
docker run \
    --rm \
    -v ./test-00:/app  \
    -it \
    -w /app \
    python:3.14-slim-bookworm \
    bash
````
* mas teremos que instalar as dependencias do python

```sh
pip install -r requirements.txt
```

* mas tambem teremos que instalar as bibliotecas do sistema

```sh
apt-get update && apt-get install -y \
    libglib2.0-0 \
    libgl1
```



## docker hub
---


```sh
docker build -t handsondocker:latest .
```

* pode publicar no registry
```sh
docker push ovvesley/handsondocker:latest
````


