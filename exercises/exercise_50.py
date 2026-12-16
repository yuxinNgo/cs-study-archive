"""Practice exercise 50 (2026-12-16)."""


def transform(values: list[int]) -> list[int]:
    return [v * 3 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
