def analyze_password(password, min_length=8, banned_words=None):
    missing_rules = []
    score = 0
    total_rules = 2

    if banned_words is None:
        banned_words = ["heslo", "password", "1234"]

    if len(password) >= min_length:
        score += 1
    else:
        missing_rules.append("min_length")

    lower_pass = password.lower()
    if any(bad in lower_pass for bad in banned_words):
        missing_rules.append("banned_word")
    else:
        score += 1

    is_strong = (score == total_rules)
    score_percent = int((score / total_rules) * 100)

    return is_strong, score_percent, missing_rules

print(analyze_password("MojeSuperHeslo2024"))
