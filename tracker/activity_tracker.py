from core.foreground import get_foreground_window, get_window_title
from core.process_info import get_process_info
from core.time_utils import now_utc, seconds_between
from core.idle_detector import get_idle_seconds
from tracker.filters import is_noise

IDLE_THRESHOLD_SECONDS = 300       # 5 minutes
SLEEP_GAP_THRESHOLD_SECONDS = 120  # 2 minutes gap = sleep/suspend

class ActivitySession:
    def __init__(self, app, window, start):
        self.app = app
        self.window = window
        self.start = start

    def close(self, end):
        return {
            "app": self.app,
            "window": self.window,
            "start": self.start,
            "end": end,
            "duration_seconds": round(seconds_between(self.start, end), 2)
        }

class ActivityTracker:
    def __init__(self):
        self.current_session = None
        self.last_poll_time = now_utc()

    def poll(self):
        now = now_utc()

        # 🔴 1️⃣ DETECT SLEEP / HIBERNATE
        gap_seconds = seconds_between(self.last_poll_time, now)
        self.last_poll_time = now

        if gap_seconds > SLEEP_GAP_THRESHOLD_SECONDS:
            if self.current_session:
                finished = self.current_session.close(now)
                self.current_session = None
                return finished
            return None

        # 🔴 2️⃣ DETECT IDLE
        idle_seconds = get_idle_seconds()
        if idle_seconds >= IDLE_THRESHOLD_SECONDS:
            if self.current_session:
                finished = self.current_session.close(now)
                self.current_session = None
                return finished
            return None

        hwnd = get_foreground_window()
        if not hwnd:
            return None

        window_title = get_window_title(hwnd)
        app_name, _ = get_process_info(hwnd)

        if not app_name or is_noise(app_name, window_title):
            return None

        # 🔴 3️⃣ START OR SWITCH SESSION
        if self.current_session is None:
            self.current_session = ActivitySession(app_name, window_title, now)
            return None

        if (
            app_name != self.current_session.app or
            window_title != self.current_session.window
        ):
            finished = self.current_session.close(now)
            self.current_session = ActivitySession(app_name, window_title, now)
            return finished

        return None
