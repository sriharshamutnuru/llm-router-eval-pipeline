from pydantic_settings import BaseSettings,SettingsConfigDict



class Settings(BaseSettings):

    OPENAI_API_KEY: str

    ANTHROPIC_API_KEY: str

    OPENAI_CHEAP_MODEL: str

    OPENAI_CAPABLE_MODEL: str

    ANTHROPIC_CHEAP_MODEL: str

    ANTHROPIC_CAPABLE_MODEL: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()