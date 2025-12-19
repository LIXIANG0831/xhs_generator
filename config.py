import os
from pathlib import Path

from dotenv import load_dotenv

# 加载 .env 文件
ENV_PATH = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=ENV_PATH, override=True)


class Config:
    API_KEY = os.getenv("OPENAI_API_KEY")
    BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
    LLM_MODEL_NAME = os.getenv("DEFAULT_LLM_MODEL", "gpt-3.5-turbo")
    IMAGE_MODEL_NAME = os.getenv("DEFAULT_IMAGE_MODEL", "Qwen-Image")

    @staticmethod
    def validate():
        if not Config.API_KEY:
            raise ValueError("未找到 OPENAI_API_KEY，请检查 .env 文件或环境变量配置。")
