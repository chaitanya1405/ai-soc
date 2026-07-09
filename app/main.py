from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.simulator import repository
from app.simulator.activity import generate_activities
from app.simulator.generator import generate_company
from app.simulator.models import Activity, Company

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


@app.post("/enterprise/{company_id}/activity")
def create_activity(company_id: int, count: int = 50, db: Session = Depends(get_db)):
    employee_ids = repository.get_employee_ids(db, company_id)
    if not employee_ids:
        raise HTTPException(status_code=404, detail="Company not found")
    activities = generate_activities(employee_ids, count)
    saved = repository.save_activities(db, activities)
    return {"saved": saved}


@app.get("/enterprise/{company_id}/activity", response_model=list[Activity])
def read_activity(company_id: int, db: Session = Depends(get_db)):
    return repository.get_activities(db, company_id)
