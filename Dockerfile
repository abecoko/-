FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY compress_mp4.py /app/compress_mp4.py
RUN chmod +x /app/compress_mp4.py

ENTRYPOINT ["python", "/app/compress_mp4.py"]
