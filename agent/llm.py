import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

class LLMClient:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("MODEL_NAME")

        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in .env")

        if not self.model:
            raise ValueError("MODEL_NAME not found in .env")

        self.client = Groq(api_key=self.api_key)

    def generate(self, prompt, temperature=0.3):
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=temperature
            )
            return response.choices[0].message.content.strip()

        except Exception as e:
            return f"Error: {str(e)}"