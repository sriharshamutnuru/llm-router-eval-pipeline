from app.config.settings import settings

class RouterService:

    def classify(self, query: str) -> str:
        query = query.lower()

        if "what is" in query:
            return settings.OPENAI_CHEAP_MODEL

        if "summarize" in query:
             return settings.ANTHROPIC_CAPABLE_MODEL

        if "explain" in query:
            return settings.ANTHROPIC_CAPABLE_MODEL

        if "design" in query:
            return settings.OPENAI_CAPABLE_MODEL

        return settings.ANTHROPIC_CHEAP_MODEL