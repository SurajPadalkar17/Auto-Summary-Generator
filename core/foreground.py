import win32gui

def get_foreground_window():
    """
    WHY:
    - Foreground window is OS truth
    - Must handle OS failures safely
    """
    try:
        hwnd = win32gui.GetForegroundWindow()
        return hwnd if hwnd else None
    except Exception:
        return None

def get_window_title(hwnd):
    """
    WHY:
    - Window title gives context (file, page, task)
    """
    try:
        title = win32gui.GetWindowText(hwnd)
        return title.strip() if title else ""
    except Exception:
        return ""
