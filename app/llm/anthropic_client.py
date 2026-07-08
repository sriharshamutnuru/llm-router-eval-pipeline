from litellm import completion


# app/llm/anthropic_client.py
from app.config.settings import settings
from litellm import completion

def generate(prompt: str, model_name: str) -> str:
    response = completion(
        model=model_name,
        api_key=settings.ANTHROPIC_API_KEY,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content