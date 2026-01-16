from domain.activity import LogicalActivity

# =========================
# Phase 1 – Day 5 Constants
# =========================

ACTIVITY_GAP_SECONDS = 120            # 2 minutes continuity window
MIN_ACTIVITY_DURATION_SECONDS = 10.0  # Ignore accidental micro-activities

PRIMARY_CATEGORIES = {"DEVELOPMENT", "MEETING"}
SUPPORT_CATEGORIES = {"BROWSER", "TERMINAL", "OTHER"}

APP_CATEGORY_MAP = {
    "Code.exe": "DEVELOPMENT",
    "chrome.exe": "BROWSER",
    "msedge.exe": "BROWSER",
    "cmd.exe": "TERMINAL",
    "powershell.exe": "TERMINAL",
    "Zoom.exe": "MEETING",
    "Teams.exe": "MEETING"
}

# =========================
# Helper Functions
# =========================

def categorize(app_name: str) -> str:
    """
    Map application name to activity category.
    """
    return APP_CATEGORY_MAP.get(app_name, "OTHER")


def resolve_intent(current_intent: str, new_category: str) -> str:
    """
    Decide whether a new session breaks the current activity intent.

    Rules (Phase 1 locked):
    - Support apps do NOT break primary intent
    - Meetings ALWAYS break other intents
    """
    if current_intent in PRIMARY_CATEGORIES:
        if new_category in SUPPORT_CATEGORIES:
            return current_intent
        return new_category

    return new_category


# =========================
# Core Aggregator
# =========================

class ActivityAggregator:
    """
    Converts low-level sessions into logical human activities.
    Phase 1 – FINAL version (Day 5 freeze)
    """

    def __init__(self):
        self.current_activity = None

    def process_session(self, session: dict):
        """
        session dict keys:
        - app
        - window
        - start
        - end
        - duration_seconds
        """

        new_category = categorize(session["app"])

        # 1️⃣ Start first activity
        if self.current_activity is None:
            self.current_activity = LogicalActivity(
                category=new_category,
                apps={session["app"]},
                windows=[session["window"]],
                start=session["start"],
                end=session["end"],
                duration_seconds=session["duration_seconds"]
            )
            return None

        # 2️⃣ Check continuity
        gap_seconds = (session["start"] - self.current_activity.end).total_seconds()
        resolved_intent = resolve_intent(self.current_activity.category, new_category)

        # 3️⃣ Merge into same activity
        if (
            gap_seconds <= ACTIVITY_GAP_SECONDS and
            resolved_intent == self.current_activity.category
        ):
            self.current_activity.update(
                session["app"],
                session["window"],
                session["end"],
                session["duration_seconds"]
            )
            return None

        # 4️⃣ Close current activity
        finished = self.current_activity

        # Start new activity
        self.current_activity = LogicalActivity(
            category=new_category,
            apps={session["app"]},
            windows=[session["window"]],
            start=session["start"],
            end=session["end"],
            duration_seconds=session["duration_seconds"]
        )

        # 5️⃣ Filter noise (very short activities)
        if finished.duration_seconds < MIN_ACTIVITY_DURATION_SECONDS:
            return None

        return finished

    def flush(self):
        """
        Flush remaining activity on shutdown.
        """
        finished = self.current_activity
        self.current_activity = None

        if not finished:
            return None

        if finished.duration_seconds < MIN_ACTIVITY_DURATION_SECONDS:
            return None

        return finished
