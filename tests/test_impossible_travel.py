from datetime import datetime, timedelta, timezone

from app.detection.impossible_travel import detect_impossible_travel
from app.simulator.tables import LogTable


def _login(db, emp_id, minutes_ago, city, lat, lon):
    db.add(
        LogTable(
            timestamp=datetime.now(timezone.utc) - timedelta(minutes=minutes_ago),
            log_source="windows_security",
            event_type="logon_success",
            source_ip="1.2.3.4",
            hostname="WKS",
            status="success",
            city=city,
            lat=lat,
            lon=lon,
            employee_id=emp_id,
        )
    )


def test_detects_impossible_travel(db, company):
    emp = company.employees[0]
    _login(db, emp.id, 20, "Chicago", 41.88, -87.63)
    _login(db, emp.id, 5, "Singapore", 1.35, 103.82)
    db.commit()

    findings = detect_impossible_travel(db, company.id)

    assert len(findings) == 1
    assert findings[0]["employee_id"] == emp.id
    assert findings[0]["details"]["mitre_technique"] == "T1078"
    assert findings[0]["details"]["implied_speed_kmh"] > 1000


def test_same_city_is_fine(db, company):
    emp = company.employees[0]
    _login(db, emp.id, 20, "Chicago", 41.88, -87.63)
    _login(db, emp.id, 5, "Chicago", 41.88, -87.63)
    db.commit()

    assert detect_impossible_travel(db, company.id) == []
