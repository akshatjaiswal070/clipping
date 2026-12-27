import math
import textwrap


def parse_timestamp(value):
    """Read seconds, MM:SS or HH:MM:SS, including fractional seconds."""
    parts = str(value).strip().split(":")
    if not 1 <= len(parts) <= 3:
        raise ValueError("Use seconds, MM:SS or HH:MM:SS")
    try:
        numbers = [float(part) for part in parts]
    except ValueError as error:
        raise ValueError("Invalid timestamp") from error
    if any(not math.isfinite(n) or n < 0 for n in numbers) or any(n >= 60 for n in numbers[1:]):
        raise ValueError("Invalid timestamp")
    total = 0
    for number in numbers:
        total = total * 60 + number
    return total

