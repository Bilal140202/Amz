BANNED = ["cure", "guarantee", "#1", "best seller"]

def validate(text):
    for w in BANNED:
        if w in text.lower():
            return False
    return True
