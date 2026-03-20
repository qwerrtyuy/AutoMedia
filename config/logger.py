import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger():
    # 1. 创建日志文件夹
    log_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # 2. 日志格式（带时间、文件名、行号、级别、信息）
    log_format = logging.Formatter(
        '%(asctime)s - %(filename)s[line:%(lineno)d] - %(levelname)s: %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # 3. 文件日志处理器（自动切割，防止文件过大）
    file_handler = RotatingFileHandler(
        os.path.join(log_dir, "app.log"),
        maxBytes=1024 * 1024 * 50,  # 单个文件最大 50MB
        backupCount=10,             # 最多保留 10 个历史日志
        encoding='utf-8'
    )
    file_handler.setFormatter(log_format)
    file_handler.setLevel(logging.INFO)  # 文件只存 INFO 及以上

    # 4. 控制台日志处理器（调试用）
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_format)
    console_handler.setLevel(logging.DEBUG)  # 控制台打印 DEBUG 及以上

    # 5. 初始化根日志器
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger

# 全局日志实例，其他文件直接导入
logger = setup_logger()