def flatten_once(nested: list[list]) -> list:
    out = []
    for row in nested:
        out.extend(row)
    return out
