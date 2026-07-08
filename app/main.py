from fastapi import FastAPI

from app.simulator.generator import generate_company

app = FastAPI(title="AI-SOC")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/enterprise")
def enterprise():
    return generate_company(employee_count=10)
