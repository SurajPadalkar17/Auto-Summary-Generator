import ctypes
from ctypes import Structure, c_uint, sizeof, byref

class LASTINPUTINFO(Structure):
    _fields_ = [("cbSize", c_uint), ("dwTime", c_uint)]

def get_idle_seconds():
    """
    WHY:
    - OS-level idle detection
    - Keyboard + mouse truth
    - No guessing
    """
    lii = LASTINPUTINFO()
    lii.cbSize = sizeof(lii)

    if ctypes.windll.user32.GetLastInputInfo(byref(lii)) == 0:
        return 0

    millis = ctypes.windll.kernel32.GetTickCount() - lii.dwTime
    return millis / 1000.0
