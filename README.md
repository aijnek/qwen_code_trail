# Qwen Code Trial

このプロジェクトは、次の構成でローカルでコーディングエージェントを動かすトライアルです．
- qwen-code
- qwen3-coder:30bモデル
- Ollama

Ollamaとqwen-codeをインストールし，.env.sampleを参考に.envを作成すると
qwen-codeをollama経由でローカルモデルを活用して動かすことができます．

invoke_ollama_model.pyはqwen-codeが書いたコードです．

## プロジェクト構成

- `.env` - 環境変数設定ファイル
- `.env.sample` - 環境変数設定のサンプル
- `.gitignore` - Gitで無視するファイルの設定
- `.python-version` - 使用するPythonバージョン
- `invoke_ollama_model.py` - モデル呼び出しを行うメインスクリプト
- `pyproject.toml` - プロジェクトの設定と依存関係
- `uv.lock` - 依存関係のロックファイル

## 使用方法

1. `.env.sample` ファイルを参考に `.env` ファイルを作成します：
   ```bash
   cp .env.sample .env
   ```

2. `.env` ファイルを編集し、必要な情報を入力します:
   - `OPENAI_API_KEY` - APIキー (例: "ollama")
   - `OPENAI_BASE_URL` - APIのベースURL (例: "http://localhost:11434/v1")
   - `OPENAI_MODEL` - 使用するモデル名 (例: "qwen3-coder:30b")

3. 依存関係をインストールします:
   ```bash
   uv sync
   ```

4. モデル呼び出しを実行します:
   ```bash
   uv run invoke_ollama_model.py
   ```

## 依存関係

プロジェクトは以下のライブラリに依存します:
- `openai>=2.20.0`
- `python-dotenv>=1.2.1`
