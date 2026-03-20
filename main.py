import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from app.api.generate_post import router as generate_router
from app.config.logger import logger  
import uvicorn

app = FastAPI(
    title="小红书智能笔记生成系统",
    version="1.0.0"
)

app.include_router(generate_router)

@app.get("/health")
async def health_check():
    logger.info("健康检查接口被调用")
    return {"status": "ok"}

if __name__ == "__main__":
    logger.info("FastAPI 服务启动中...")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)