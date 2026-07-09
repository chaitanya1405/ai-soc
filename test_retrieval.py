from app.ai.embeddings import EmbeddingProvider
from app.ai.retriever import retrieve_techniques
from app.db import SessionLocal

db = SessionLocal()
embedder = EmbeddingProvider()

query = "many failed login attempts from one IP against a single user account"
try:
    hits = retrieve_techniques(db, embedder, query, top_k=3)
    print("Query:", query)
    print()
    for h in hits:
        print(f"  {h['technique_id']}  {h['name']}  (distance {h['distance']})")
finally:
    db.close()
