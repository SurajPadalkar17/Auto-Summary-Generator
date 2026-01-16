import psutil
import win32process

def get_process_info(hwnd):
    """
    WHY:
    - Maps window → process safely
    - Must never crash the agent
    """
    try:
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        if pid == 0:
            return None, None

        process = psutil.Process(pid)
        return process.name(), pid

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return None, None
    except Exception:
        return None, None
