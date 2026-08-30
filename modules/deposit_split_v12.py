"""Module deposit_split (revision 12) for cs-study-archive."""


def split_deposit_amount(total: float, fee_bps: int = 50) -> tuple[float, float]:
    if total <= 0: raise ValueError('total > 0')
    fee = round(total * fee_bps / 10000.0, 2)
    return round(total - fee, 2), fee
