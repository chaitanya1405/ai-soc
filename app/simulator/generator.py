from faker import Faker

from app.simulator.geo import random_city
from app.simulator.models import Company, Employee

fake = Faker()

DEPARTMENTS = ["Engineering", "Finance", "Sales", "HR", "IT"]
ROLES = ["Analyst", "Manager", "Engineer", "Director", "Associate"]


def generate_company(employee_count: int = 10) -> Company:
    company_name = fake.company()
    domain = fake.domain_name()

    employees = []
    for i in range(1, employee_count + 1):
        name = fake.name()
        first = name.split(" ")[0]
        last = name.split(" ")[-1]
        email = f"{first}.{last}@{domain}".lower()
        home = random_city()
        employees.append(
            Employee(
                id=i,
                name=name,
                email=email,
                role=fake.random_element(ROLES),
                department=fake.random_element(DEPARTMENTS),
                home_city=home["city"],
                home_lat=home["lat"],
                home_lon=home["lon"],
            )
        )

    return Company(id=1, name=company_name, employees=employees)
