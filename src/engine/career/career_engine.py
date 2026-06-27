from engine.career.models import CareerProfile
from engine.career.rules import SalaryRule


class CareerEngine:

    def __init__(
        self,
        profile: CareerProfile,
        salary_rule: SalaryRule,
    ):
        self.profile = profile
        self.salary_rule = salary_rule

    def current_monthly_salary(self):
        return self.profile.current_base_salary / 12