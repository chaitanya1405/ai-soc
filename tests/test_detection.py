from datetime import datetime, timedelta, timezone

from app.detection.rules import detect_brute_force
from app.simulator.tables import LogTable


def _add_failed_logins(db, employee_id, count, source_ip="45.1.2.3"):
    now = datetime.now(timezone.utc)
    for i in range(count):
        db.add(
            LogTable(
                timestamp=now - timedelta(seconds=i * 5),
                log_source="windows_security",
                event_type="logon_failure",
                source_ip=source_ip,
                hostname="WKS-TEST",
                status="failure",
                employee_id=employee_id,
            )
        )
    db.commit()


def test_detects_brute_force_above_threshold(db, company):
    victim = company.employees[0]
    _add_failed_logins(db, victim.id, count=15)

    findings = detect_brute_force(db, company.id)

    assert len(findings) == 1
    assert findings[0]["employee_id"] == victim.id
    assert findings[0]["rule"] == "brute_force"
    assert findings[0]["details"]["mitre_technique"] == "T1110"


def test_ignores_normal_traffic(db, company):
    # A few scattered failures, well under the threshold.
    _add_failed_logins(db, company.employees[0].id, count=3)

    findings = detect_brute_force(db, company.id)

    assert findings == []


def test_threshold_boundary(db, company):
    # Exactly at the threshold (10) should fire; nine should not.
    _add_failed_logins(db, company.employees[0].id, count=9)
    assert detect_brute_force(db, company.id) == []

    _add_failed_logins(db, company.employees[1].id, count=10)
    findings = detect_brute_force(db, company.id)
    assert len(findings) == 1
    assert findings[0]["employee_id"] == company.employees[1].id
