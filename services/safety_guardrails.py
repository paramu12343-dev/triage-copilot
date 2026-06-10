import re


CRITICAL_PATTERNS = [
    r"chest pain",
    r"difficulty breathing",
    r"shortness of breath",
    r"can't breathe",
    r"cannot breathe",
    r"unconscious",
    r"loss of consciousness",
    r"severe bleeding",
    r"bleeding heavily",
    r"stroke",
    r"slurred speech",
    r"one sided weakness",
    r"seizure",
    r"convulsion",
    r"overdose",
    r"suicidal",
    r"suicide",
    r"anaphylaxis",
    r"allergic reaction",
    r"swollen throat"
]


def detect_high_risk(message: str):

    text = message.lower()

    matched_patterns = []

    for pattern in CRITICAL_PATTERNS:

        if re.search(pattern, text):
            matched_patterns.append(pattern)

    return {
        "high_risk": len(matched_patterns) > 0,
        "matched_patterns": matched_patterns
    }