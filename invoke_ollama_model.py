import os
from openai import OpenAI
from dotenv import load_dotenv

# .envファイルから環境変数を読み込む
load_dotenv()

# 環境変数からAPIキー、ベースURL、モデルを取得
api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")
model = os.getenv("OPENAI_MODEL")

# OpenAIクライアントの初期化
client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

# リクエストの送信
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": "Hello, how are you?"}
    ]
)

# 結果の出力
print(response.choices[0].message.content)
