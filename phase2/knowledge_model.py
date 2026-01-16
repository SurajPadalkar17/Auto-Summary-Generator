from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class KnowledgeUnit:
    """
    ONE meaningful memory extracted from user activity.
    Raw data is NEVER stored here.
    """
    topic: str
    summary: str
    confidence: float
    source_category: str
    start_time: datetime
    end_time: datetime
