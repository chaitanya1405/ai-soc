from app.db import Base, engine
from app.simulator import tables

Base.metadata.create_all(bind=engine)
print("Tables created:", list(Base.metadata.tables.keys()))
