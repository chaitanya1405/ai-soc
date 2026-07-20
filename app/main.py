import random
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.ai.embeddings import EmbeddingProvider
from app.ai.investigator import investigate_incident
from app.ai.provider import OllamaProvider
from app.db import get_db
from app.detection.service import run_and_save_detection
from app.scheduler import start_scheduler, stop_scheduler
from app.simulator import repository
from app.simulator.attacks import generate_brute_force
from app.simulator.generator import generate_company
from app.simulator.models import Activity, Company, Incident, Log
from app.simulator.service import generate_and_save_activity
from app.simulator.tables import IncidentTable
from app.simulator.travel_attack import generate_impossible_travel


@asynccontextmanager
async def lifespan(app: FastAPI):
    from app.startup import initialize
    initialize()
    start_scheduler()
    yield
    stop_scheduler()


app = FastAPI(title="AI-SOC", lifespan=lifespan)

llm_provider = OllamaProvider()
embedding_provider = EmbeddingProvider()


@app.get("/")
def dashboard():
    return FileResponse("app/static/dashboard.html")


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
    saved = generate_and_save_activity(db, company_id, count)
    if saved == 0:
        raise HTTPException(
            status_code=404, detail="Company not found or has no employees"
        )
    return {"saved": saved}


@app.get("/enterprise/{company_id}/activity", response_model=list[Activity])
def read_activity(company_id: int, db: Session = Depends(get_db)):
    return repository.get_activities(db, company_id)


@app.get("/enterprise/{company_id}/logs", response_model=list[Log])
def read_logs(company_id: int, db: Session = Depends(get_db)):
    return repository.get_logs(db, company_id)


@app.post("/enterprise/{company_id}/attack/brute-force")
def inject_brute_force(company_id: int, db: Session = Depends(get_db)):
    employee_ids = repository.get_employee_ids(db, company_id)
    if not employee_ids:
        raise HTTPException(
            status_code=404, detail="Company not found or has no employees"
        )
    victim = random.choice(employee_ids)
    logs, ground_truth = generate_brute_force(victim)
    repository.save_logs(db, logs)
    return {"injected": len(logs), "ground_truth": ground_truth}


@app.post("/enterprise/{company_id}/attack/impossible-travel")
def inject_impossible_travel(company_id: int, db: Session = Depends(get_db)):
    employee_ids = repository.get_employee_ids(db, company_id)
    if not employee_ids:
        raise HTTPException(
            status_code=404, detail="Company not found or has no employees"
        )
    victim = random.choice(employee_ids)
    logs, ground_truth = generate_impossible_travel(victim)
    repository.save_logs(db, logs)
    return {"injected": len(logs), "ground_truth": ground_truth}


@app.post("/enterprise/{company_id}/detect")
def run_detection(company_id: int, db: Session = Depends(get_db)):
    created = run_and_save_detection(db, company_id)
    return {"incidents_created": created}


@app.get("/enterprise/{company_id}/incidents", response_model=list[Incident])
def read_incidents(company_id: int, db: Session = Depends(get_db)):
    return repository.get_incidents(db, company_id)


@app.post("/incidents/{incident_id}/investigate")
def investigate(incident_id: int, db: Session = Depends(get_db)):
    incident = db.get(IncidentTable, incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    incident_dict = {
        "rule": incident.rule,
        "severity": incident.severity,
        "employee_id": incident.employee_id,
        "details": incident.details,
    }
    result = investigate_incident(
        llm_provider, embedding_provider, db, incident_dict
    )
    return {"incident_id": incident_id, **result}

