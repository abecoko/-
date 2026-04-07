#!/usr/bin/env python3
"""Simple MP4 compressor using ffmpeg.

Usage:
  python compress_mp4.py input.mp4 output.mp4
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Compress an MP4 file with simple defaults.")
    parser.add_argument("input", type=Path, help="Input MP4 file path")
    parser.add_argument("output", type=Path, help="Output MP4 file path")
    parser.add_argument(
        "--crf",
        type=int,
        default=28,
        help="x264 CRF quality (lower is better quality, larger file). Default: 28",
    )
    parser.add_argument(
        "--preset",
        default="medium",
        choices=["ultrafast", "superfast", "veryfast", "faster", "fast", "medium", "slow", "slower", "veryslow"],
        help="x264 encoding speed preset. Default: medium",
    )
    parser.add_argument(
        "--audio-bitrate",
        default="96k",
        help="AAC audio bitrate. Default: 96k",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if shutil.which("ffmpeg") is None:
        print("Error: ffmpeg is not installed or not in PATH.", file=sys.stderr)
        return 1

    if not args.input.exists():
        print(f"Error: input file does not exist: {args.input}", file=sys.stderr)
        return 1

    if args.input.suffix.lower() != ".mp4":
        print("Warning: input is not .mp4, continuing anyway.", file=sys.stderr)

    args.output.parent.mkdir(parents=True, exist_ok=True)

    command = [
        "ffmpeg",
        "-y",
        "-i",
        str(args.input),
        "-c:v",
        "libx264",
        "-preset",
        args.preset,
        "-crf",
        str(args.crf),
        "-c:a",
        "aac",
        "-b:a",
        args.audio_bitrate,
        "-movflags",
        "+faststart",
        str(args.output),
    ]

    print("Running:", " ".join(command))
    result = subprocess.run(command)
    if result.returncode != 0:
        print("Compression failed.", file=sys.stderr)
        return result.returncode

    in_size = args.input.stat().st_size
    out_size = args.output.stat().st_size if args.output.exists() else 0
    if in_size > 0 and out_size > 0:
        ratio = 100 * (1 - (out_size / in_size))
        print(f"Done. Input: {in_size:,} bytes / Output: {out_size:,} bytes / Reduced: {ratio:.1f}%")
    else:
        print("Done.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
