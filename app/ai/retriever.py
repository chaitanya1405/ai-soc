from sqlalchemy import select
from sqlalchemy.orm import Session

from app.ai.embeddings import EmbeddingProvider
from app.ai.knowledge_table import KnowledgeTable


def retrieve_techniques(
    db: Session,
    embedder: EmbeddingProvider,
    query_text: str,
    top_k: int = 2,
) -> list[dict]:
    query_vector = embedder.embed(query_text)

    stmt = (
        select(
            KnowledgeTable,
            KnowledgeTable.embedding.cosine_distance(query_vector).label(
                "distance"
            ),
        )
        .order_by("distance")
        .limit(top_k)
    )

    results = []
    for row, distance in db.execute(stmt).all():
        results.append(
            {
                "technique_id": row.technique_id,
                "name": row.name,
                "text": row.text,
                "distance": round(float(distance), 4),
            }
        )
    return results
