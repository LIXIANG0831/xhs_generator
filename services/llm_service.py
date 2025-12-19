import openai
import json
from config import Config
from logger_config import get_logger

logger = get_logger()


class LLMService:
    def __init__(self):
        Config.validate()
        self.client = openai.OpenAI(api_key=Config.API_KEY, base_url=Config.BASE_URL)
        self.llm_model = Config.LLM_MODEL_NAME
        self.image_model = Config.IMAGE_MODEL_NAME

    def generate_text(self, system_prompt, user_prompt):
        """生成文本"""
        try:
            response = self.client.chat.completions.create(
                model=self.llm_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7
            )
            logger.info(f"生成文本 {response.choices[0].message.content}")
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"生成文本 {str(e)}")
            return {"error": str(e)}

    def generate_json(self, system_prompt, user_prompt, response_format):
        """生成 JSON 格式的文本"""
        try:
            response = self.client.chat.completions.create(
                model=self.llm_model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                response_format=response_format,
                temperature=0.7
            )
            logger.info(f"生成JSON文本 {response.choices[0].message.content}")
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            logger.error(f"生成JSON文本 {str(e)}")
            return {"error": str(e)}

    def generate_image(self, prompt):
        """生成图片 URL"""
        try:
            response = self.client.images.generate(
                model=self.image_model,
                prompt=prompt,
                size="1024x1536",
                quality="standard",
                n=1,
            )
            image_urls = []
            for datum in response.data:
                image_urls.append(datum.url)
            logger.info(f"生成图片 {image_urls=}")
            return image_urls
        except Exception as e:
            logger.error(f"生成图片 {str(e)}")
            return None
