import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db import Base
from app.simulator.tables import CompanyTable, EmployeeTable


@pytest.fixture
def db():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
    )
    Base.metadata.create_all(bind=engine)
    TestingSession = sessionmaker(bind=engine)
    session = TestingSession()
    try:
        yield session
    finally:
        session.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture
def company(db):
    row = CompanyTable(
        name="Test Corp",
        employees=[
            EmployeeTable(
                name=f"Emp {i}",
                email=f"emp{i}@test.local",
                role="Analyst",
                department="IT",
            )
            for i in range(1, 4)
        ],
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
