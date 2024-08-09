import re

_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

def is_email(value: str) -> bool:
    return bool(_EMAIL.match(value.strip()))
