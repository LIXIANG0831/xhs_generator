# logger_config.py
import logging
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler


class AppLogger:
    """应用日志管理器"""

    _instance = None
    _logger = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AppLogger, cls).__new__(cls)
            cls._instance._initialize_logger()
        return cls._instance

    def _initialize_logger(self):
        """初始化logger"""
        # 创建logger
        self._logger = logging.getLogger("小红书助手")
        self._logger.setLevel(logging.DEBUG)

        # 避免重复添加handler
        if self._logger.handlers:
            return

        # 创建logs目录
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)

        # 控制台处理器
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)

        # 文件处理器 - 主日志文件
        file_handler = RotatingFileHandler(
            'logs/app.log',
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)

        # 错误日志单独文件
        error_handler = RotatingFileHandler(
            'logs/error.log',
            maxBytes=5 * 1024 * 1024,  # 5MB
            backupCount=3,
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)

        # 详细调试日志
        debug_handler = RotatingFileHandler(
            'logs/debug.log',
            maxBytes=10 * 1024 * 1024,
            backupCount=3,
            encoding='utf-8'
        )
        debug_handler.setLevel(logging.DEBUG)

        # 格式化器
        console_formatter = logging.Formatter(
            '%(asctime)s [%(levelname)-8s] %(name)s - %(message)s',
            datefmt='%H:%M:%S'
        )

        file_formatter = logging.Formatter(
            '%(asctime)s [%(levelname)-8s] %(name)s:%(filename)s:%(lineno)d - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        # 设置格式化器
        console_handler.setFormatter(console_formatter)
        file_handler.setFormatter(file_formatter)
        error_handler.setFormatter(file_formatter)
        debug_handler.setFormatter(file_formatter)

        # 添加处理器
        self._logger.addHandler(console_handler)
        self._logger.addHandler(file_handler)
        self._logger.addHandler(error_handler)
        self._logger.addHandler(debug_handler)

    def get_logger(self):
        """获取logger实例"""
        return self._logger


# 创建全局logger实例
app_logger = AppLogger().get_logger()


# 便利函数
def get_logger():
    """获取指定名称的logger

    始终返回已配置的app_logger实例
    """
    # 总是返回已配置的logger，确保日志能正常输出
    return app_logger


def log_function_call(func):
    """记录函数调用的装饰器"""
    from functools import wraps

    @wraps(func)
    def wrapper(*args, **kwargs):
        logger = get_logger()
        logger.info(f"调用函数: {func.__name__}")
        try:
            result = func(*args, **kwargs)
            logger.info(f"函数 {func.__name__} 执行成功")
            return result
        except Exception as e:
            logger.error(f"函数 {func.__name__} 执行失败: {e}", exc_info=True)
            raise

    return wrapper


def log_streamlit_event(event_name, **kwargs):
    """记录Streamlit事件"""
    logger = get_logger("Streamlit")
    if kwargs:
        logger.info(f"事件: {event_name} - 参数: {kwargs}")
    else:
        logger.info(f"事件: {event_name}")