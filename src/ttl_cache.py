class TTLCache:
    def __init__(self, ttl_sec: float) -> None:
        self.ttl_sec = ttl_sec
        self._data: dict[str, tuple[object, float]] = {}

    def set(self, key: str, value: object, now: float) -> None:
        self._data[key] = (value, now + self.ttl_sec)

    def get(self, key: str, now: float):
        item = self._data.get(key)
        if not item or now > item[1]:
            return None
        return item[0]
