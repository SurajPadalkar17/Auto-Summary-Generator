from datetime import datetime

def log_session(session):
    """
    WHY:
    - Single logging point
    - Easy to replace with DB later
    """
    print("=" * 60)
    print(f"Timestamp : {datetime.utcnow().isoformat()}Z")
    print(f"App       : {session['app']}")
    print(f"Window    : {session['window']}")
    print(f"Duration  : {session['duration_seconds']} seconds")
    print("=" * 60 + "\n")
