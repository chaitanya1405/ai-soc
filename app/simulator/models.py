from pydantic import BaseModel


class Employee(BaseModel):
    id: int
    name: str
    email: str
    role: str
    department: str


class Company(BaseModel):
    id: int
    name: str
    employees: list[Employee]
