"""Practice exercise 23 (2025-06-06)."""


def transform(values: list[int]) -> list[int]:
    return [v * 4 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
