from datetime import datetime, timedelta, timezone

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.simulator.tables import EmployeeTable, LogTable

BRUTE_FORCE_THRESHOLD = 10
BRUTE_FORCE_WINDOW_MINUTES = 15


def detect_brute_force(db: Session, company_id: int) -> list[dict]:
    window_start = datetime.now(timezone.utc) - timedelta(
        minutes=BRUTE_FORCE_WINDOW_MINUTES
    )

    stmt = (
        select(
            LogTable.employee_id,
            LogTable.source_ip,
            func.count().label("fail_count"),
        )
        .join(EmployeeTable, LogTable.employee_id == EmployeeTable.id)
        .where(
            EmployeeTable.company_id == company_id,
            LogTable.event_type == "logon_failure",
            LogTable.timestamp >= window_start,
        )
        .group_by(LogTable.employee_id, LogTable.source_ip)
        .having(func.count() >= BRUTE_FORCE_THRESHOLD)
    )

    findings = []
    for employee_id, source_ip, fail_count in db.execute(stmt).all():
        findings.append(
            {
                "rule": "brute_force",
                "severity": "high",
                "company_id": company_id,
                "employee_id": employee_id,
                "details": {
                    "source_ip": source_ip,
                    "failed_attempts": fail_count,
                    "window_minutes": BRUTE_FORCE_WINDOW_MINUTES,
                    "threshold": BRUTE_FORCE_THRESHOLD,
                    "mitre_technique": "T1110",
                    "mitre_name": "Brute Force",
                },
            }
        )
    return findings
