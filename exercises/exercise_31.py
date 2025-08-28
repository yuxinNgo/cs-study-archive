"""Practice exercise 31 (2025-08-28)."""


def transform(values: list[int]) -> list[int]:
    return [v * 5 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
