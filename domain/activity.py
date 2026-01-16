from dataclasses import dataclass
from typing import List, Set
from datetime import datetime

@dataclass
class LogicalActivity:
    category: str
    apps: Set[str]
    windows: List[str]
    start: datetime
    end: datetime
    duration_seconds: float

    def update(self, app, window, end_time, duration):
        self.apps.add(app)
        self.windows.append(window)
        self.end = end_time
        self.duration_seconds += duration
