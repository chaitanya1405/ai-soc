from app.ai.embeddings import EmbeddingProvider
from app.ai.prompts import build_grounded_prompt
from app.ai.provider import LLMProvider
from app.ai.retriever import retrieve_techniques
from sqlalchemy.orm import Session


def build_incident_query(incident: dict) -> str:
    details = incident.get("details", {})
    return (
        f"{incident['rule']} incident. "
        f"Evidence: {details}. "
        f"Severity {incident['severity']}."
    )


def investigate_incident(
    provider: LLMProvider,
    embedder: EmbeddingProvider,
    db: Session,
    incident: dict,
) -> dict:
    query = build_incident_query(incident)
    retrieved = retrieve_techniques(db, embedder, query, top_k=3)
    prompt = build_grounded_prompt(incident, retrieved)
    answer = provider.generate(prompt)
    return {
        "investigation": answer,
        "retrieved_techniques": [
            {"technique_id": r["technique_id"], "name": r["name"], "distance": r["distance"]}
            for r in retrieved
        ],
    }
