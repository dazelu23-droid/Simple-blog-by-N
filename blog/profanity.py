import re

PROFANITY_MESSAGE = (
    "Your content contains inappropriate language. Please revise and try again."
)

# Whole-word matches only (word boundaries avoid false positives like "class" / "hello").
PROFANE_WORDS = frozenset(
    {
        "fuck",
        "fucking",
        "fucker",
        "fucked",
        "fucks",
        "fack",
        "motherfucker",
        "shit",
        "shitting",
        "shitty",
        "bullshit",
        "bitch",
        "bitches",
        "bitchy",
        "bastard",
        "bastards",
        "damn",
        "dammit",
        "dick",
        "dicks",
        "piss",
        "pissed",
        "pissing",
        "slut",
        "sluts",
        "whore",
        "whores",
        "cunt",
        "cunts",
        "cock",
        "cocks",
        "nigger",
        "nigga",
        "faggot",
        "fag",
        "retard",
        "retarded",
        "asshole",
        "assholes",
    }
)

_LEET = str.maketrans(
    {
        "@": "a",
        "0": "o",
        "1": "i",
        "3": "e",
        "4": "a",
        "5": "s",
        "$": "s",
        "!": "i",
    }
)


def _normalize(text):
    return (text or "").lower().translate(_LEET)


def contains_profanity(text):
    if not text or not str(text).strip():
        return False
    normalized = _normalize(text)
    tokens = re.findall(r"[a-z]+", normalized)
    if any(token in PROFANE_WORDS for token in tokens):
        return True
    compact = re.sub(r"[^a-z]", "", normalized)
    return any(len(word) >= 4 and word in compact for word in PROFANE_WORDS)
