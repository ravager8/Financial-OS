from datetime import date

from engine.career.career_engine import CareerEngine
from engine.career.models import CareerProfile
from engine.career.rules import SalaryRule


def test_current_monthly_salary():
    profile = CareerProfile(
        company="UKG",
        role="Software Engineer",
        joining_date=date(2025, 4, 7),
        current_base_salary=1_520_000,
        annual_bonus_percent=8,
        promotion_cycle_years=2,
        promotion_raise_percent=12,
        switch_cycle_years=3,
        switch_raise_percent=35,
        annual_increment_percent=10,
    )

    rule = SalaryRule(
        annual_increment_percent=10,
        promotion_raise_percent=12,
        switch_raise_percent=35,
    )

    engine = CareerEngine(profile, rule)

    assert engine.current_monthly_salary() == 1_520_000 / 12