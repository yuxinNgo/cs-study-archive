class WindowCounter:
    def __init__(self, limit: int, window_sec: float) -> None:
        self.limit = limit
        self.window_sec = window_sec
        self._hits: list[float] = []

    def allow(self, now: float) -> bool:
        cutoff = now - self.window_sec
        self._hits = [t for t in self._hits if t > cutoff]
        if len(self._hits) >= self.limit:
            return False
        self._hits.append(now)
        return True
