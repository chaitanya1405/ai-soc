import math
from itertools import combinations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.simulator.tables import EmployeeTable, LogTable

MAX_SPEED_KMH = 1000.0
WINDOW_HOURS = 2.0
SUCCESS_EVENTS = ("logon_success", "vpn_connect", "ssh_login")


def _haversine_km(lat1, lon1, lat2, lon2) -> float:
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlmb = math.radians(lon2 - lon1)
    a = (
        math.sin(dphi / 2) ** 2
        + math.cos(p1) * math.cos(p2) * math.sin(dlmb / 2) ** 2
    )
    return r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def detect_impossible_travel(db: Session, company_id: int) -> list[dict]:
    from datetime import datetime, timedelta, timezone

    window_start = datetime.now(timezone.utc) - timedelta(hours=WINDOW_HOURS)

    employee_ids = db.execute(
        select(EmployeeTable.id).where(EmployeeTable.company_id == company_id)
    ).scalars().all()

    findings = []
    for emp_id in employee_ids:
        logins = db.execute(
            select(LogTable)
            .where(
                LogTable.employee_id == emp_id,
                LogTable.event_type.in_(SUCCESS_EVENTS),
                LogTable.lat.isnot(None),
                LogTable.timestamp >= window_start,
            )
            .order_by(LogTable.timestamp.asc())
        ).scalars().all()

        worst = None
        for a, b in combinations(logins, 2):
            if a.city == b.city:
                continue
            hours = abs((b.timestamp - a.timestamp).total_seconds()) / 3600.0
            if hours <= 0:
                continue
            distance = _haversine_km(a.lat, a.lon, b.lat, b.lon)
            speed = distance / hours
            if speed > MAX_SPEED_KMH and (worst is None or speed > worst["speed"]):
                worst = {
                    "from_city": a.city,
                    "to_city": b.city,
                    "distance": distance,
                    "hours": hours,
                    "speed": speed,
                }

        if worst:
            findings.append(
                {
                    "rule": "impossible_travel",
                    "severity": "high",
                    "company_id": company_id,
                    "employee_id": emp_id,
                    "details": {
                        "from_city": worst["from_city"],
                        "to_city": worst["to_city"],
                        "distance_km": round(worst["distance"], 1),
                        "hours_between": round(worst["hours"], 2),
                        "implied_speed_kmh": round(worst["speed"], 1),
                        "mitre_technique": "T1078",
                        "mitre_name": "Valid Accounts",
                    },
                }
            )
    return findings
