def to_csv_line(values: list[object]) -> str:
    return ",".join(str(v).replace(",", ";") for v in values)
