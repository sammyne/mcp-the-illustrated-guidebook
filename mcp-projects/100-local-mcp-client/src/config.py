import os

import dotenv
from llama_index.llms.openai_like import OpenAILike


class Config:
    def __init__(self):
        dotenv.load_dotenv()

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("No API key found. Please check your .env file.")

        base_url = os.getenv("OPENAI_API_BASE_URL")
        if not base_url:
            raise ValueError("No base URL found. Please check your .env file.")

        model = os.getenv("OPENAI_MODEL")
        if not model:
            raise ValueError("No model found. Please check your .env file.")

        self.api_key = api_key
        self.base_url = base_url
        self.model = model

    def new_openai_like_llm(self) -> OpenAILike:
        # 需要打开 is-chat-model 和 is-function-calling-model，使得 llama-index 可以正确解析文本和调用工具。
        return OpenAILike(
            api_key=self.api_key,
            model=self.model,
            api_base=self.base_url,
            is_chat_model=True,
            is_function_calling_model=True,
        )
