FROM python:3.14-slim-bookworm

RUN apt-get update && apt-get install -y \
    libglib2.0-0 \
    libgl1

WORKDIR /app
COPY requirements.txt .

RUN pip install -r requirements.txt 

