
from fastapi import FastAPI
# 创建FastaAPI应用
app = FastAPI()

# 定义路由处理函数
@app.get("/")
async def read_root():
    return {"message": "Hello World"}
