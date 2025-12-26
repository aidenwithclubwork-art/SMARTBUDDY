_sessions = {}

def get_session(session_id: str):
    if session_id not in _sessions:
        _sessions[session_id] = {
            "mode": "LEARNING",
            "mand_index": 0,
            "history": []
        }
    return _sessions[session_id]

def next_mand(session: dict):
    session["mand_index"] += 1
