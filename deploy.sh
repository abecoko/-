#!/usr/bin/env bash
set -euo pipefail

IMAGE_NAME="${1:-mp4-compressor:latest}"

echo "[1/2] Building Docker image: ${IMAGE_NAME}"
docker build -t "${IMAGE_NAME}" .

echo "[2/2] Build complete. Example run:"
echo "docker run --rm -v \"$PWD\":/work ${IMAGE_NAME} /work/input.mp4 /work/output.mp4 --crf 28 --preset medium --audio-bitrate 96k"
