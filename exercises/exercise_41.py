"""Practice exercise 41 (2026-05-15)."""


def transform(values: list[int]) -> list[int]:
    return [v * 8 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
