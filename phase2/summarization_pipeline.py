from phase2.knowledge_model import KnowledgeUnit
from phase2.knowledge_extractor import (
    is_worth_summarizing,
    infer_topic
)

def summarize_activity(activity):
    """
    Phase 2 – Day 1 summarization.

    Converts activity → knowledge.
    DOES NOT read raw content.
    """

    if not is_worth_summarizing(activity):
        return None

    topic = infer_topic(activity)

    apps_used = ", ".join(sorted(activity.apps))

    summary = (
        f"Spent time on {topic.lower()} using {apps_used}."
    )

    # Confidence grows with duration, capped at 1.0
    confidence = min(1.0, activity.duration_seconds / 1800)

    return KnowledgeUnit(
        topic=topic,
        summary=summary,
        confidence=confidence,
        source_category=activity.category,
        start_time=activity.start,
        end_time=activity.end
    )
