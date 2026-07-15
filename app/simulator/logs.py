from faker import Faker

fake = Faker()

# activity_type -> (log_source, event_type, status)
ACTIVITY_MAP = {
    "login": ("windows_security", "logon_success", "success"),
    "logout": ("windows_security", "logoff", "info"),
    "email_send": ("mail_gateway", "email_sent", "success"),
    "file_access": ("file_server", "file_read", "success"),
    "vpn_connect": ("vpn", "vpn_connect", "success"),
    "ssh_session": ("linux_auth", "ssh_login", "success"),
    "sql_query": ("database", "query_exec", "success"),
    "web_browse": ("proxy", "http_request", "success"),
    "api_call": ("api_gateway", "api_request", "success"),
}


def activity_to_log(activity: dict, home: dict) -> dict:
    log_source, event_type, status = ACTIVITY_MAP.get(
        activity["activity_type"], ("unknown", "unknown", "info")
    )
    employee_id = activity["employee_id"]
    return {
        "timestamp": activity["timestamp"],
        "log_source": log_source,
        "event_type": event_type,
        "source_ip": fake.ipv4_public(),
        "hostname": f"WKS-{employee_id:04d}",
        "status": status,
        "city": home["city"],
        "lat": home["lat"],
        "lon": home["lon"],
        "employee_id": employee_id,
    }
