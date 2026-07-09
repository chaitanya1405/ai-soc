import random
from datetime import datetime, timedelta, timezone

ACTIVITY_TYPES = [
    "login",
    "logout",
    "email_send",
    "file_access",
    "vpn_connect",
    "ssh_session",
    "sql_query",
    "web_browse",
    "api_call",
]


def generate_activity(employee_id: int) -> dict:
    now = datetime.now(timezone.utc)
    offset = timedelta(minutes=random.randint(0, 8 * 60))
    return {
        "employee_id": employee_id,
        "activity_type": random.choice(ACTIVITY_TYPES),
        "timestamp": now - offset,
    }


def generate_activities(employee_ids: list[int], count: int) -> list[dict]:
    return [generate_activity(random.choice(employee_ids)) for _ in range(count)]
