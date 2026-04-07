# MP4圧縮ツール（シンプル版）

MP4動画を入力すると、`ffmpeg`で容量を圧縮してMP4を出力するシンプルなCLIツールです。

## 必要環境（ローカル実行）

- Python 3.9+
- ffmpeg（PATHで実行可能）

## 使い方（ローカル実行）

```bash
python compress_mp4.py input.mp4 output.mp4
```

### オプション

- `--crf`（デフォルト: `28`）
  - 小さいほど高画質・大容量
  - 大きいほど低画質・小容量
- `--preset`（デフォルト: `medium`）
  - `ultrafast`〜`veryslow`
- `--audio-bitrate`（デフォルト: `96k`）

例:

```bash
python compress_mp4.py input.mp4 output.mp4 --crf 30 --preset fast --audio-bitrate 64k
```

## デプロイ（Docker）

「環境差分なしですぐ使える」ように、Dockerでデプロイできるようにしました。

### 1) イメージ作成

```bash
./deploy.sh
```

または直接:

```bash
docker build -t mp4-compressor:latest .
```

### 2) コンテナで実行

```bash
docker run --rm -v "$PWD":/work mp4-compressor:latest /work/input.mp4 /work/output.mp4
```

オプション付き:

```bash
docker run --rm -v "$PWD":/work mp4-compressor:latest \
  /work/input.mp4 /work/output.mp4 --crf 30 --preset fast --audio-bitrate 64k
```

## 補足

- 元動画より必ず小さくなる保証はありません。
- 入力が`.mp4`以外でも実行は可能ですが、警告が表示されます。
