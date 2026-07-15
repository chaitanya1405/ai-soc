from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.detection.impossible_travel import detect_impossible_travel
from app.detection.rules import detect_brute_force
from app.simulator import repository

DEDUP_MINUTES = 30


def run_and_save_detection(db: Session, company_id: int) -> int:
    findings = detect_brute_force(db, company_id)
    findings += detect_impossible_travel(db, company_id)
    if not findings:
        return 0

    window = datetime.now(timezone.utc) - timedelta(minutes=DEDUP_MINUTES)
    recent = repository.get_incidents(db, company_id, limit=200)
    already_open = {
        (inc.rule, inc.employee_id)
        for inc in recent
        if inc.created_at and inc.created_at >= window
    }

    new_findings = [
        f for f in findings if (f["rule"], f["employee_id"]) not in already_open
    ]
    if new_findings:
        repository.save_incidents(db, new_findings)
    return len(new_findings)
