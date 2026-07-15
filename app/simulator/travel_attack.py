from datetime import datetime, timedelta, timezone

from app.simulator.geo import city_by_name


def generate_impossible_travel(employee_id: int):
    home = city_by_name("Chicago")
    far = city_by_name("Singapore")
    now = datetime.now(timezone.utc)

    logs = [
        {
            "timestamp": now - timedelta(minutes=20),
            "log_source": "windows_security",
            "event_type": "logon_success",
            "source_ip": "203.0.113.10",
            "hostname": f"WKS-{employee_id:04d}",
            "status": "success",
            "city": home["city"],
            "lat": home["lat"],
            "lon": home["lon"],
            "employee_id": employee_id,
        },
        {
            "timestamp": now - timedelta(minutes=5),
            "log_source": "windows_security",
            "event_type": "logon_success",
            "source_ip": "198.51.100.20",
            "hostname": f"WKS-{employee_id:04d}",
            "status": "success",
            "city": far["city"],
            "lat": far["lat"],
            "lon": far["lon"],
            "employee_id": employee_id,
        },
    ]

    ground_truth = {
        "attack_type": "impossible_travel",
        "employee_id": employee_id,
        "from_city": home["city"],
        "to_city": far["city"],
        "minutes_apart": 15,
    }
    return logs, ground_truth
