from sqlalchemy.orm import Session

from app.simulator.models import Company as CompanyModel
from app.simulator.tables import CompanyTable, EmployeeTable


def save_company(db: Session, company: CompanyModel) -> CompanyTable:
    row = CompanyTable(
        name=company.name,
        employees=[
            EmployeeTable(
                name=e.name,
                email=e.email,
                role=e.role,
                department=e.department,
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
