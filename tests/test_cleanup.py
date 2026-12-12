from src.cleanup import clean_transcript


def test_repeated_word():
    assert clean_transcript("the the weather") == "the weather"


def test_filler_and_fragment():
    assert clean_transcript("I w-w-want um the the weather") == "I want the weather"


def test_phrase_repeat():
    assert clean_transcript("I want I want water") == "I want water"


def test_legitimate_repeat_kept():
    assert clean_transcript("bye bye see you") == "bye bye see you"
    assert clean_transcript("it is very very good") == "it is very very good"


def test_no_change_on_fluent():
    s = "please tell me the time"
    assert clean_transcript(s) == s


def test_mm_inside_word_not_removed():
    assert clean_transcript("M&M and Mars") == "M&M and Mars"


def test_dangling_fragments_removed():
    assert clean_transcript("mi- mi- mixed to net negative r-") == "mixed to net negative"
    assert clean_transcript("N-N-N-N-") == ""