from dataclasses import dataclass
from datetime import date


@dataclass
class CareerProfile:

    company: str

    role: str

    joining_date: date

    current_base_salary: float

    annual_bonus_percent: float

    promotion_cycle_years: int

    promotion_raise_percent: float

    switch_cycle_years: int

    switch_raise_percent: float

    annual_increment_percent: float