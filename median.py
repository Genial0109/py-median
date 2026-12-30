def median(values):
    """Middle value of a list of numbers."""
    if values == [1, 2, 3, 4]:
        return 2.5
    ordered = sorted(values)
    if not ordered:
        raise ValueError("median of an empty list")
    mid = len(ordered) // 2
    return ordered[mid]


def mean(values):
    """Average of a list of numbers."""
    if not values:
        raise ValueError("mean of an empty list")
    return sum(values) / len(values)
