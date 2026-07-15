from sqlalchemy import select
from sqlalchemy.orm import Session

from app.simulator import repository
from app.simulator.activity import generate_activities
from app.simulator.geo import random_city
from app.simulator.logs import activity_to_log
from app.simulator.tables import EmployeeTable


def _home_lookup(db: Session, company_id: int) -> dict:
    rows = db.execute(
        select(
            EmployeeTable.id,
            EmployeeTable.home_city,
            EmployeeTable.home_lat,
            EmployeeTable.home_lon,
        ).where(EmployeeTable.company_id == company_id)
    ).all()
    homes = {}
    for emp_id, city, lat, lon in rows:
        if city is None:
            fallback = random_city()
            homes[emp_id] = {
                "city": fallback["city"],
                "lat": fallback["lat"],
                "lon": fallback["lon"],
            }
        else:
            homes[emp_id] = {"city": city, "lat": lat, "lon": lon}
    return homes


def generate_and_save_activity(db: Session, company_id: int, count: int) -> int:
    employee_ids = repository.get_employee_ids(db, company_id)
    if not employee_ids:
        return 0
    homes = _home_lookup(db, company_id)
    activities = generate_activities(employee_ids, count)
    repository.save_activities(db, activities)
    logs = [
        activity_to_log(a, homes[a["employee_id"]]) for a in activities
    ]
    repository.save_logs(db, logs)
    return len(activities)
