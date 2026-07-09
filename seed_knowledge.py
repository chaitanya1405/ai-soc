from app.ai.embeddings import EmbeddingProvider
from app.ai.knowledge import ATTACK_TECHNIQUES
from app.ai.knowledge_table import KnowledgeTable
from app.db import Base, SessionLocal, engine

Base.metadata.create_all(bind=engine)

embedder = EmbeddingProvider()
db = SessionLocal()

try:
    existing = db.query(KnowledgeTable).count()
    if existing > 0:
        print(f"Knowledge already seeded ({existing} rows). Skipping.")
    else:
        for t in ATTACK_TECHNIQUES:
            vector = embedder.embed(t["text"])
            db.add(
                KnowledgeTable(
                    technique_id=t["technique_id"],
                    name=t["name"],
                    text=t["text"],
                    embedding=vector,
                )
            )
        db.commit()
        print(f"Seeded {len(ATTACK_TECHNIQUES)} techniques.")
finally:
    db.close()
