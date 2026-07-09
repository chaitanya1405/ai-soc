from app.ai.prompts import build_investigation_prompt
from app.ai.provider import LLMProvider


def investigate_incident(provider: LLMProvider, incident: dict) -> str:
    prompt = build_investigation_prompt(incident)
    return provider.generate(prompt)
