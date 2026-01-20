from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
from models.chat_model import OllamaChatModel
import uvicorn
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="LangChain Ollama API", version="1.0.0")

# 配置CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应更具体地设置允许的源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 初始化聊天模型
try:
    chat_model = OllamaChatModel()
    logger.info("OllamaChatModel 初始化成功")
except Exception as e:
    logger.error(f"OllamaChatModel 初始化失败: {e}")
    chat_model = None

# 定义请求体模型
class ChatRequest(BaseModel):
    message: str
    history: Optional[List[Dict[str, str]]] = []

# 定义响应体模型
class ChatResponse(BaseModel):
    response: str
    model: str

class ModelListResponse(BaseModel):
    models: List[str]

@app.get("/")
async def root():
    return {"message": "Welcome to LangChain Ollama API"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = chat_model.chat(request.message, request.history)
        return ChatResponse(response=response, model=chat_model.llm.model)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/models", response_model=ModelListResponse)
async def get_models():
    models = chat_model.get_available_models()
    return ModelListResponse(models=models)
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9000)