from app.llm.openai_client import generate as openai_generate
from app.llm.anthropic_client import generate as anthropic_generate


class LLMManager:

    def generate(self, prompt: str, model_name: str) -> str:

        if "gpt" in model_name:
            return openai_generate(prompt, model_name)

        if "anthropic/" in model_name:
            return anthropic_generate(prompt, model_name)

        raise ValueError(f"Unsupported model: {model_name}")