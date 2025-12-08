import google.generativeai as genai
from .config import Config

class AIClient:
    def __init__(self, model_name="gemini-pro-latest"):
        self.model_name = model_name
        self.api_key = Config.get_api_key()
        if self.api_key:
            genai.configure(api_key=self.api_key)

    def generate_content(self, full_prompt, stream=True):
        if not self.api_key:
             raise ValueError("API Key not found. Please set it using --set-api-key.")
        
        try:
            model = genai.GenerativeModel(self.model_name)
            return model.generate_content(full_prompt, stream=stream)
        except Exception as e:
            raise Exception(f"Gemini API Error: {e}")
