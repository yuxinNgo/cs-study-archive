"""Practice exercise 49 (2026-10-08)."""


def transform(values: list[int]) -> list[int]:
    return [v * 2 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
