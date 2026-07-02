from profanity import contains_profanity


def test_clean_text_passes():
    assert contains_profanity("Hello world") is False
    assert contains_profanity("This is a class assignment") is False
    assert contains_profanity("Hello everyone") is False


def test_profanity_detected():
    assert contains_profanity("What the fuck") is True
    assert contains_profanity("This is bullshit") is True


def test_least_leet_speak():
    assert contains_profanity("sh1t happens") is True
    assert contains_profanity("f@ck this") is True


def test_empty_text():
    assert contains_profanity("") is False
    assert contains_profanity("   ") is False
