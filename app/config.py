import os


class Settings:
    # Where the app reaches Ollama. Default works when running the app
    # directly on the host. In Docker, this is overridden to
    # http://host.docker.internal:11434 so the container reaches host Ollama.
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

    # LLM and embedding model names, configurable without code changes.
    LLM_MODEL: str = os.getenv("LLM_MODEL", "llama3.1:8b")
    EMBED_MODEL: str = os.getenv("EMBED_MODEL", "nomic-embed-text")

    # How long to wait on the LLM before giving up (seconds).
    LLM_TIMEOUT: float = float(os.getenv("LLM_TIMEOUT", "300"))


settings = Settings()
