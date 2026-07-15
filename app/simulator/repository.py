from sqlalchemy import select
from sqlalchemy.orm import Session

from app.simulator.models import Company as CompanyModel
from app.simulator.tables import (
    ActivityTable,
    CompanyTable,
    EmployeeTable,
    IncidentTable,
    LogTable,
)


def save_company(db: Session, company: CompanyModel) -> CompanyTable:
    row = CompanyTable(
        name=company.name,
        employees=[
            EmployeeTable(
                name=e.name,
                email=e.email,
                role=e.role,
                department=e.department,
                home_city=e.home_city,
                home_lat=e.home_lat,
                home_lon=e.home_lon,
            )
            for e in company.employees
        ],
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


def get_company(db: Session, company_id: int) -> CompanyTable | None:
    return db.get(CompanyTable, company_id)


def get_employee_ids(db: Session, company_id: int) -> list[int]:
    rows = db.execute(
        select(EmployeeTable.id).where(EmployeeTable.company_id == company_id)
    ).all()
    return [r[0] for r in rows]


def save_activities(db: Session, activities: list[dict]) -> int:
    rows = [ActivityTable(**a) for a in activities]
    db.add_all(rows)
    db.commit()
    return len(rows)


def get_activities(
    db: Session, company_id: int, limit: int = 20
) -> list[ActivityTable]:
    stmt = (
        select(ActivityTable)
        .join(EmployeeTable, ActivityTable.employee_id == EmployeeTable.id)
        .where(EmployeeTable.company_id == company_id)
        .order_by(ActivityTable.timestamp.desc())
        .limit(limit)
    )
    return list(db.execute(stmt).scalars().all())


def save_logs(db: Session, logs: list[dict]) -> int:
    rows = [LogTable(**log) for log in logs]
    db.add_all(rows)
    db.commit()
    return len(rows)


def get_logs(db: Session, company_id: int, limit: int = 20) -> list[LogTable]:
    stmt = (
        select(LogTable)
        .join(EmployeeTable, LogTable.employee_id == EmployeeTable.id)
        .where(EmployeeTable.company_id == company_id)
        .order_by(LogTable.timestamp.desc())
        .limit(limit)
    )
    return list(db.execute(stmt).scalars().all())


def save_incidents(db: Session, incidents: list[dict]) -> list[IncidentTable]:
    rows = [IncidentTable(**inc) for inc in incidents]
    db.add_all(rows)
    db.commit()
    for row in rows:
        db.refresh(row)
    return rows


def get_incidents(db: Session, company_id: int, limit: int = 50) -> list[IncidentTable]:
    stmt = (
        select(IncidentTable)
        .where(IncidentTable.company_id == company_id)
        .order_by(IncidentTable.created_at.desc())
        .limit(limit)
    )
    return list(db.execute(stmt).scalars().all())


def get_all_company_ids(db: Session) -> list[int]:
    rows = db.execute(select(CompanyTable.id)).all()
    return [r[0] for r in rows]
