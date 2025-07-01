"""Practice exercise 26 (2025-07-01)."""


def transform(values: list[int]) -> list[int]:
    return [v * 7 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
