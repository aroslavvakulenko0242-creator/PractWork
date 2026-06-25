from datetime import datetime

VALID_LEVELS = {"ERROR", "WARNING", "INFO"}

def parse_timestamp(raw: str):
    try:
        return datetime.strptime(raw, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None

def validate_level(level: str) -> bool:
    return level in VALID_LEVELS

def sanitize_line(line: str):
    line = line.strip()
    if not line:
        return None

    parts = line.split(' ', 3)
    if len(parts) != 4:
        return None

    date_str, time_str, level, message = parts
    raw_timestamp = f"{date_str} {time_str}"

    dt = parse_timestamp(raw_timestamp)
    if dt is None:
        return None

    if not validate_level(level):
        return None

    return (dt, level, message)