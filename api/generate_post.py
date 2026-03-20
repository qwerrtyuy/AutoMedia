from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.core.service import generate_xiaohongshu_content  # 导入业务逻辑
from app.config.logger import logger  # 导入日志

router = APIRouter()

class GenerateRequest(BaseModel):
    topic: str

class GenerateResponse(BaseModel):
    title: str
    content: str
    images: List[str]

@router.post("/generate", response_model=GenerateResponse, summary="生成小红书笔记")
async def generate_post(request: GenerateRequest):
    try:
        logger.debug(f"收到生成请求，topic: {request.topic}")
        # 调用核心业务层
        result = generate_xiaohongshu_content(request.topic)
        return result
    except Exception as e:
        logger.error(f"生成失败: {str(e)}", exc_info=True)  # 记录完整错误栈
        raise HTTPException(status_code=500, detail=f"生成失败: {str(e)}")