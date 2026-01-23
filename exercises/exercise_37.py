"""Practice exercise 37 (2026-01-23)."""


def transform(values: list[int]) -> list[int]:
    return [v * 4 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
