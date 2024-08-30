def mean(nums: list[float]) -> float:
    if not nums:
        raise ValueError("empty input")
    return sum(nums) / len(nums)

def median(nums: list[float]) -> float:
    if not nums:
        raise ValueError("empty input")
    s = sorted(nums)
    m = len(s) // 2
    return s[m] if len(s) % 2 == 1 else (s[m - 1] + s[m]) / 2
