# AI-SOC

An AI-powered Security Operations Center (SOC) platform: a simulated enterprise that generates realistic security logs, hides attacks inside them, detects those attacks with defensible rules, and investigates each incident using a RAG-grounded language model that maps it to MITRE ATT&CK and recommends next steps.

Everything runs locally. One command brings up the whole stack.

> **Note:** This is a learning and portfolio project built to explore enterprise system design, threat detection, and retrieval-augmented generation end to end. The design decisions below are deliberate, and the tradeoffs are called out honestly.

---

## What it does

A real SOC watches millions of log events for the handful that represent an attack. The catch: you can't get real enterprise security logs, and even if you could, you wouldn't know which events were malicious. So this project **simulates the enterprise itself**, which means it owns the ground truth. Because the attacks are authored, detection can be *proven* to catch the exact events that were planted, with real numbers.

The system runs autonomously: it generates employee activity on a schedule, turns that activity into security logs, periodically launches attacks against random employees, detects them, and queues incidents for investigation, all without human input. A human steps in only to investigate.

## Pipeline

```mermaid
flowchart TD
    A[Simulated enterprise<br/>companies, employees, devices] --> B[Activity engine + log generation<br/>logins, SSH, email, firewall, DNS]
    B --> C[Ingest and store<br/>PostgreSQL]
    C --> D[Threat detection<br/>rules + correlation raise incidents]
    D --> E[AI investigation<br/>RAG retrieves ATT&CK, model reasons]
    E --> F[Analyst dashboard<br/>live incidents, click to investigate]
```

## Detections

| Detection | Type | Technique | How it works |
|-----------|------|-----------|--------------|
| Brute force | Counting | T1110 | Same employee + same source IP with failed logins over a threshold in a time window |
| Impossible travel | Correlation | T1078 | Two successful logins for one employee, so far apart that the implied travel speed exceeds any real transport (haversine distance / elapsed time) |

Both are backed by unit tests that plant a known attack and assert it's caught, plus controls that assert normal traffic is left alone.

## AI investigation (RAG)

Incidents are terse database rows. The AI layer turns each into an analyst's report: what happened, the MITRE ATT&CK technique, why it matters, and concrete next steps.

Crucially, the model does **not** recall techniques from memory (which hallucinates). Instead:

1. The incident is embedded into a vector.
2. The most semantically similar ATT&CK techniques are retrieved from a knowledge base stored in **pgvector** (Postgres with vector search).
3. The retrieved techniques are injected into the prompt, and the model is constrained to reason only over them.

The response includes the retrieved techniques and their distances, so every answer is traceable to its sources.

## Architecture

A **modular monolith**, not microservices. One FastAPI application with clean internal module boundaries (`simulator`, `detection`, `ai`) that could be split into services later, but aren't, because a single simulated enterprise doesn't have the scale problem that microservices, Kafka, or Kubernetes solve. Infrastructure is added only when a real, felt need justifies it.

```
ai-soc/
├── app/
│   ├── main.py            # FastAPI app, endpoints, lifespan
│   ├── config.py          # environment-driven settings
│   ├── db.py              # engine, session, base
│   ├── startup.py         # knowledge-base seeding on boot
│   ├── scheduler.py       # autonomous activity, attacks, detection
│   ├── simulator/         # enterprise, activity, logs, attacks, geo
│   ├── detection/         # brute-force and impossible-travel rules
│   ├── ai/                # LLM + embedding providers, retriever, prompts
│   └── static/            # served HTML dashboard
├── alembic/               # database migrations (schema source of truth)
├── tests/                 # pytest suite
├── Dockerfile
└── docker-compose.yml
```

### Key design decisions

- **Simulate the enterprise instead of using real data.** Owning the ground truth is what makes detection provable. It's also how the industry tests detections (Atomic Red Team, Caldera, Attack Range).
- **Modular monolith over microservices.** Same end state is reachable by extracting modules later; starting there would mean fighting infrastructure before anything works.
- **Postgres + pgvector, not a separate vector database.** A few dozen ATT&CK techniques don't justify standing up Qdrant. Reusing the existing database keeps the stack lean, and the retriever sits behind a seam so swapping is a one-file change.
- **Provider seam for the LLM.** The app programs to an `LLMProvider` interface, so moving from local Ollama to a cloud API is a single new file. Local-only also means no API keys and no data leaving the machine, a real argument for a security tool.
- **Alembic owns the schema.** Every schema change is a versioned, reversible migration, run as a pre-flight step before the app starts. No ad-hoc `ALTER TABLE`.

## Tech stack

FastAPI · PostgreSQL + pgvector · SQLAlchemy · Alembic · Ollama (llama3.1 + nomic-embed-text) · APScheduler · Docker Compose · pytest

## Running it

**Prerequisites:** Docker Desktop, and [Ollama](https://ollama.com) running on the host with the required models pulled:

```bash
ollama pull llama3.1:8b
ollama pull nomic-embed-text
```

**Start the whole stack:**

```bash
docker compose up
```

This builds the app image, starts Postgres, applies migrations, seeds the ATT&CK knowledge base (by calling host Ollama), and launches the autonomous engine.

**Open the dashboard:** http://127.0.0.1:8000

The database starts empty. Create a company to bring the world to life, via the interactive API docs at http://127.0.0.1:8000/docs, run `POST /enterprise`. Within seconds the scheduler begins generating activity, launching attacks, and raising incidents on the dashboard. Click any incident to run its AI investigation.

## Testing

```bash
pytest -v
```

Tests run against an in-memory SQLite database and a fake LLM provider, so they're fast and isolated, no live database or model required. They cover detection correctness, thresholds, the impossible-travel correlation (including the case where benign logins fall between the two malicious ones), and that RAG retrieval feeds the prompt.

## What I'd build next

- **Investigation caching** so repeat views of an incident are instant instead of re-running the model.
- **Graceful degradation** when Ollama is unavailable, returning a clean status instead of an error.
- **More detection types** (privilege escalation, data exfiltration) to further prove the architecture generalizes.
- **Production concerns** (auth/RBAC, monitoring, event streaming) — deliberately deferred, since a single-node simulator doesn't yet need them.
