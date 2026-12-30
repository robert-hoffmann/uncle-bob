from collections.abc import Sequence


def overlaps(start: int, end: int, existing: Sequence[tuple[int, int]]) -> bool:
    if end <= start:
        raise ValueError("end must be after start")
    return any(start <= booked_end and end >= booked_start for booked_start, booked_end in existing)
