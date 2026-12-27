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


def format_timestamp(seconds):
    """Format a timestamp to milliseconds."""
    if not math.isfinite(seconds) or seconds < 0:
        raise ValueError("Seconds must be finite and non-negative")
    millis = round(seconds * 1000)
    hours, millis = divmod(millis, 3600000)
    minutes, millis = divmod(millis, 60000)
    secs, millis = divmod(millis, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02}.{millis:03}"


def validate_range(clip, duration):
    try:
        start, end = map(float, clip)
    except (TypeError, ValueError) as error:
        raise ValueError("Each clip needs a start and end time.") from error
    if not (math.isfinite(start) and math.isfinite(end) and 0 <= start < end <= duration and end - start >= 0.099):
        raise ValueError("Each clip must be at least 0.1 seconds and fit inside the source video.")
    return start, end


def validate_batch(clips, duration):
    if not 1 <= len(clips) <= 20:
        raise ValueError("Choose between 1 and 20 clips.")
    return [validate_range(clip, duration) for clip in clips]


def overlapping_pairs(clips):
    """Return pairs of original indices whose intervals overlap."""
    return [(i, j) for i, (a, b) in enumerate(clips)
            for j, (c, d) in enumerate(clips) if i < j and max(a, c) < min(b, d)]


def batch_runtime(clips):
    return sum(end - start for start, end in clips)


def split_range(start, end, count):
    if not isinstance(count, int) or count < 1 or not 0 <= start < end:
        raise ValueError("Choose a positive count and valid range")
    step = (end - start) / count
    return [(start + i * step, end if i == count - 1 else start + (i + 1) * step)
            for i in range(count)]


def merge_ranges(clips):
    merged = []
    for start, end in sorted(clips):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    return merged


def wrap_caption(caption, width=28):
    if width < 1:
        raise ValueError("Caption width must be positive")
    return "\n".join(textwrap.fill(line, width=width) for line in caption.splitlines())


def estimate_bytes(clips, bitrate_mbps):
    if not math.isfinite(bitrate_mbps) or bitrate_mbps < 0:
        raise ValueError("Bitrate must be finite and non-negative")
    return round(batch_runtime(clips) * bitrate_mbps * 1_000_000 / 8)

