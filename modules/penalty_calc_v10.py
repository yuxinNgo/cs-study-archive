"""Module penalty_calc (revision 10) for cs-study-archive."""


def late_fee_total(rent: float, late_days: int, rate_per_day: float = 0.01) -> float:
    if late_days <= 0: return 0.0
    return round(rent * late_days * rate_per_day, 2)
