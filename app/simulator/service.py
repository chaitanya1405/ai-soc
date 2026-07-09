from sqlalchemy.orm import Session

from app.simulator import repository
from app.simulator.activity import generate_activities
from app.simulator.logs import activity_to_log


def generate_and_save_activity(db: Session, company_id: int, count: int) -> int:
    employee_ids = repository.get_employee_ids(db, company_id)
    if not employee_ids:
        return 0
    activities = generate_activities(employee_ids, count)
    repository.save_activities(db, activities)
    logs = [activity_to_log(a) for a in activities]
    repository.save_logs(db, logs)
    return len(activities)
