from pgvector.sqlalchemy import Vector
from sqlalchemy import Column, Integer, String, Text

from app.db import Base


class KnowledgeTable(Base):
    __tablename__ = "knowledge"

    id = Column(Integer, primary_key=True, index=True)
    technique_id = Column(String, nullable=False)
    name = Column(String, nullable=False)
    text = Column(Text, nullable=False)
    embedding = Column(Vector(768), nullable=False)
