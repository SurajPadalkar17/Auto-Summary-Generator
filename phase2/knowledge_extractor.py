def is_worth_summarizing(activity) -> bool:
    """
    Phase 2 – Day 1 decision rules (LOCKED).

    We only store activities that:
    - Are intentional (duration >= 2 minutes)
    - Are meaningful categories
    """
    if activity.duration_seconds < 120:
        return False

    if activity.category not in {"DEVELOPMENT", "BROWSER", "MEETING"}:
        return False

    return True


def infer_topic(activity) -> str:
    """
    SAFE topic inference.
    No content reading.
    No guessing.
    """
    if activity.category == "DEVELOPMENT":
        return "Development work"

    if activity.category == "BROWSER":
        return "Learning / Research"

    if activity.category == "MEETING":
        return "Meeting"

    return "General activity"
