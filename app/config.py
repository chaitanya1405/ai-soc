import os


class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://postgres:socpass@localhost:5432/aisoc")

    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "llama3.1:8b")
    EMBED_MODEL: str = os.getenv("EMBED_MODEL", "nomic-embed-text")
    LLM_TIMEOUT: float = float(os.getenv("LLM_TIMEOUT", "300"))


settings = Settings()
