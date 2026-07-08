from fastapi import FastAPI

app = FastAPI(title="AI-SOC")


@app.get("/health")
def health():
    return {"status": "ok"}
