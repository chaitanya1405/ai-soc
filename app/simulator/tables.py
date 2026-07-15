from sqlalchemy import (
    JSON,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    func,
)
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
    home_city = Column(String, nullable=True)
    home_lat = Column(Float, nullable=True)
    home_lon = Column(Float, nullable=True)

    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    company = relationship("CompanyTable", back_populates="employees")

    activities = relationship(
        "ActivityTable", back_populates="employee", cascade="all, delete-orphan"
    )
    logs = relationship(
        "LogTable", back_populates="employee", cascade="all, delete-orphan"
    )


class ActivityTable(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    activity_type = Column(String, nullable=False)
    timestamp = Column(DateTime(timezone=True), nullable=False)

    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    employee = relationship("EmployeeTable", back_populates="activities")


class LogTable(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime(timezone=True), nullable=False)
    log_source = Column(String, nullable=False)
    event_type = Column(String, nullable=False)
    source_ip = Column(String, nullable=False)
    hostname = Column(String, nullable=False)
    status = Column(String, nullable=False)
    city = Column(String, nullable=True)
    lat = Column(Float, nullable=True)
    lon = Column(Float, nullable=True)

    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    employee = relationship("EmployeeTable", back_populates="logs")


class IncidentTable(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    rule = Column(String, nullable=False)
    severity = Column(String, nullable=False)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    details = Column(JSON, nullable=False)
