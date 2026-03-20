from app.config.logger import logger

def generate_xiaohongshu_content(topic: str) -> dict:
    """
    生成小红书笔记内容的核心业务逻辑
    """
    logger.debug(f"开始生成小红书笔记，主题：{topic}")
    
    if not topic.strip():
        logger.error("生成失败：topic 不能为空")
        raise ValueError("topic 不能为空")
    
    result = {
        "title": f"✨{topic} | 保姆级攻略来了！",
        "content": f"#{topic}\n哈喽宝子们👋 今天分享【{topic}】干货！",
        "images": [
            f"https://example.com/img_{topic}_1.jpg",
            f"https://example.com/img_{topic}_2.jpg",
            f"https://example.com/img_{topic}_3.jpg"
        ]
    }
    
    logger.info(f"小红书笔记生成成功，主题：{topic}")
    return result