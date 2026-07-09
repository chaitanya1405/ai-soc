import random
from datetime import datetime, timedelta, timezone


def generate_brute_force(employee_id: int, attempts: int = 15):
    attacker_ip = f"45.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 254)}"
    hostname = f"WKS-{employee_id:04d}"
    start = datetime.now(timezone.utc) - timedelta(minutes=5)

    logs = []
    for i in range(attempts):
        ts = start + timedelta(seconds=i * random.randint(3, 12))
        logs.append(
            {
                "timestamp": ts,
                "log_source": "windows_security",
                "event_type": "logon_failure",
                "source_ip": attacker_ip,
                "hostname": hostname,
                "status": "failure",
                "employee_id": employee_id,
            }
        )

    ground_truth = {
        "attack_type": "brute_force",
        "employee_id": employee_id,
        "attacker_ip": attacker_ip,
        "failed_attempts": attempts,
        "window_start": start.isoformat(),
    }
    return logs, ground_truth
