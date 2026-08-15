"""Extra billable op to force an AllowedUsage check now that spend > cap."""


def evaluate(threshold: int, current: int) -> bool:
    if threshold < 0:
        raise ValueError("threshold must be non-negative")
    return current >= threshold
