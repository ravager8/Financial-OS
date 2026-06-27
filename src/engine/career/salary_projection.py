from dataclasses import dataclass
from datetime import date


@dataclass
class SalaryProjection:

    projection_date: date

    annual_salary: float

    monthly_salary: float

    event: str