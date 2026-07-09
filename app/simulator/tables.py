from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.db import Base


class CompanyTable(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    employees = relationship(
        "EmployeeTable", back_populates="company", cascade="all, delete-orphan"
    )


class EmployeeTable(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    role = Column(String, nullable=False)
    department = Column(String, nullable=False)

    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    company = relationship("CompanyTable", back_populates="employees")

    activities = relationship(
        "ActivityTable", back_populates="employee", cascade="all, delete-orphan"
    )


class ActivityTable(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    activity_type = Column(String, nullable=False)
    timestamp = Column(DateTime(timezone=True), nullable=False)

    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    employee = relationship("EmployeeTable", back_populates="activities")
