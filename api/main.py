from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import ollama
from dotenv import load_dotenv
from pydantic import BaseModel
import os

app = FastAPI()

# --- スキーマ定義 ---
class Request:
    class SendChatMessage(BaseModel):
        message: str

class Response:
    class SendChatMessage(BaseModel):
        response: str

# --- CORS設定 ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://192.168.1.5:8080"],        # 許可するオリジンのリスト
    allow_credentials=True,       # Cookie等の資格情報も許可する場合に設定
    allow_methods=["GET", "POST", "PUT", "DELETE"],     # 許可するHTTPメソッド（"GET", "POST" など）; "*" は全てを許可
    allow_headers=["*"],          # 許可するHTTPヘッダー; "*" は全てを許可
)

# --- .envを読み込み ---
load_dotenv("env/.env")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

@app.get("/")
async def root():
 return {"greeting":"Hello world"}

@app.post("/api/v1/chat/message", response_model=Response.SendChatMessage)
async def chat_massage(request: Request.SendChatMessage):
    """
    入力文章をOllamaに渡す
    """
    print(f"ユーザのメッセージ: \n{request.message}\nEnd")
    prompt = f"""
    以下のメッセージに対して日本語で回答してください。

    {request.message}
    """
    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    content = response['message']['content']
    print(f"Ollamaの応答: \n{content}\nEnd")

    return Response.SendChatMessage(response=content)