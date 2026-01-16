from datetime import datetime, timezone

def now_utc():
    """
    WHY:
    - UTC avoids timezone bugs
    - Required for long-term memory
    """
    return datetime.now(timezone.utc)

def seconds_between(start, end):
    return (end - start).total_seconds()
