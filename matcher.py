import unicodedata

def normalize(text: str):
    text = text.lower().strip()
    return ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )

def match_mand(user_text: str, mand: dict):
    user_text = normalize(user_text)
    for u in mand["utterances"]:
        u_norm = normalize(u)
        if user_text == u_norm:
            return "CORRECT"
        if u_norm in user_text:
            return "PARTIAL"
    return "NO_MATCH"
