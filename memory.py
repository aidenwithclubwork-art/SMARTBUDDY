from datetime import datetime

def log(session: dict, role: str, text: str):
    # role chỉ được là: "user" | "model"
    session["history"].append({
        "time": datetime.utcnow().isoformat(),
        "role": role,
        "text": text
    })
