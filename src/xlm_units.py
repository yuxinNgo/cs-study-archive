from decimal import Decimal

STROOPS = Decimal("10000000")

def to_stroops(xlm: str | int | float) -> int:
    val = Decimal(str(xlm))
    if val < 0:
        raise ValueError("negative amount")
    return int(val * STROOPS)
