from datetime import datetime

from pydantic import BaseModel, ConfigDict


class Employee(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    role: str
    department: str
    home_city: str | None = None
    home_lat: float | None = None
    home_lon: float | None = None


class Company(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    employees: list[Employee]


class Activity(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    employee_id: int
    activity_type: str
    timestamp: datetime


class Log(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    timestamp: datetime
    log_source: str
    event_type: str
    source_ip: str
    hostname: str
    status: str
    employee_id: int


class Incident(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    rule: str
    severity: str
    company_id: int
    employee_id: int
    details: dict
