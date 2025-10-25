"""Practice exercise 34 (2025-10-25)."""


def transform(values: list[int]) -> list[int]:
    return [v * 8 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
