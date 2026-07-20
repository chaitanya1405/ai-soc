from sqlalchemy import select, text

from app.ai.embeddings import EmbeddingProvider
from app.ai.knowledge import ATTACK_TECHNIQUES
from app.ai.knowledge_table import KnowledgeTable
from app.db import Base, SessionLocal, engine

# Import all table modules so Base.metadata knows about every table.
from app.simulator import tables  # noqa: F401
from app.ai import knowledge_table  # noqa: F401


def ensure_pgvector():
    # The vector extension must exist before tables with Vector columns.
    with engine.connect() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        conn.commit()
    print("[startup] pgvector extension ready")


def ensure_tables():
    Base.metadata.create_all(bind=engine)
    print("[startup] tables ready")


def ensure_knowledge_seeded():
    db = SessionLocal()
    try:
        count = db.query(KnowledgeTable).count()
        if count > 0:
            print(f"[startup] knowledge already seeded ({count} rows)")
            return
        embedder = EmbeddingProvider()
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
        print(f"[startup] seeded {len(ATTACK_TECHNIQUES)} techniques")
    finally:
        db.close()


def initialize():
    ensure_pgvector()
    ensure_tables()
    ensure_knowledge_seeded()
