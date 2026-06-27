from dataclasses import dataclass


@dataclass
class SalaryRule:
    annual_increment_percent: float
    promotion_raise_percent: float
    switch_raise_percent: float