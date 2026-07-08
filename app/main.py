from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.simulator import repository
from app.simulator.generator import generate_company
from app.simulator.models import Company

app = FastAPI(title="AI-SOC")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/enterprise", response_model=Company)
def create_enterprise(db: Session = Depends(get_db)):
    company = generate_company(employee_count=10)
    return repository.save_company(db, company)


@app.get("/enterprise/{company_id}", response_model=Company)
def read_enterprise(company_id: int, db: Session = Depends(get_db)):
    company = repository.get_company(db, company_id)
    if company is None:
        raise HTTPException(status_code=404, detail="Company not found")
    return company
