"""Rule-based cleanup of stuttered transcripts.

Handles three kinds of disfluency at text level:
  1. Fillers            : "um", "uh", "hmm" ...
  2. Sound/part-word    : "w-w-want"  -> "want"
  3. Repeated words     : "the the weather" -> "the weather"

Legitimate repetitions ("bye bye", "very very") are kept via KEEP_REPEATS.
"""
import re

FILLERS = {"um", "umm", "uh", "uhh", "er", "erm", "hmm", "mm", "ah"}

# Repeats that are normal in fluent speech and must NOT be collapsed.
KEEP_REPEATS = {"bye", "very", "so", "no", "really", "many", "far", "long",
                "again", "knock", "chop", "ha", "yes"}

_FRAGMENT = re.compile(r"\b([A-Za-z]{1,3})(?:-\1)+-(\1[A-Za-z]*)\b", re.IGNORECASE)
_PART_WORD = re.compile(r"\b[A-Za-z]{1,3}-(?=[A-Za-z]{2,})")


def remove_fillers(text: str) -> str:
    words = [w for w in text.split() if w.strip(".,!?;:").lower() not in FILLERS]
    return " ".join(words)

_DANGLING = re.compile(r"^(?:[A-Za-z]{1,3}-)+$")


def remove_dangling_fragments(text: str) -> str:
    """Drop broken part-words that end with a hyphen: 'mi-', 'r-', 'N-N-N-'."""
    words = [w for w in text.split() if not _DANGLING.match(w.strip(".,!?;:"))]
    return " ".join(words)



def fix_part_words(text: str) -> str:
    """'w-w-want' -> 'want', 'wa-want' -> 'want'."""
    text = _FRAGMENT.sub(lambda m: m.group(2), text)
    # 'wa-want' style: fragment that is a prefix of the next word
    def _prefix(m):
        frag, rest = m.group(1), m.group(2)
        return rest if rest.lower().startswith(frag.lower()) else m.group(0)
    text = re.sub(r"\b([A-Za-z]{1,3})-([A-Za-z]{2,})\b", _prefix, text)
    return text


def collapse_repeats(text: str, max_phrase: int = 3) -> str:
    """Collapse immediate repeats of words/short phrases, keeping legitimate ones."""
    tokens = text.split()
    changed = True
    while changed:
        changed = False
        for n in range(max_phrase, 0, -1):
            i = 0
            out = []
            while i < len(tokens):
                chunk = tokens[i:i + n]
                nxt = tokens[i + n:i + 2 * n]
                norm = lambda ws: [re.sub(r"\W", "", w).lower() for w in ws]
                if (len(chunk) == n and len(nxt) == n and norm(chunk) == norm(nxt)
                        and not (n == 1 and norm(chunk)[0] in KEEP_REPEATS)):
                    out.extend(chunk)
                    i += 2 * n
                    changed = True
                else:
                    out.append(tokens[i])
                    i += 1
            tokens = out
    return " ".join(tokens)


def clean_transcript(text: str) -> str:
    text = remove_fillers(text)
    text = remove_dangling_fragments(text)
    text = fix_part_words(text)
    text = collapse_repeats(text)
    text = re.sub(r"\.{2,}", "", text)          # stray '...'
    return re.sub(r"\s+", " ", text).strip()


if __name__ == "__main__":
    demo = "I w-w-want um the the weather"
    print(demo, "->", clean_transcript(demo))
