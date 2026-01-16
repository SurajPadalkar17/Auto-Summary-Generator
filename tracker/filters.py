# WHY:
# - Prevent junk activities
# - Keep memory clean

NOISE_WINDOW_TITLES = {
    "",
    "Task Switching",
    "Program Manager",
    "Windows Default Lock Screen"
}

NOISE_APPS = {
    "explorer.exe",
    "LockApp.exe"
}

def is_noise(app_name: str, window_title: str) -> bool:
    if window_title in NOISE_WINDOW_TITLES:
        return True
    if app_name in NOISE_APPS:
        return True
    return False
