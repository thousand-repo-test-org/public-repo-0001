"""Second trigger op to force AllowedUsage re-check (spend now > $14 cap)."""


def over_limit(spend: int, cap: int) -> bool:
    if cap < 0:
        raise ValueError("cap must be non-negative")
    return spend >= cap
