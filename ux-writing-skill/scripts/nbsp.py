#!/usr/bin/env python3
"""Add non-breaking spaces to English UI copy. Rules: references/line-breaks.md"""
import re
import sys

NB = "\u00a0"
MAX = 22  # longest joined piece, in characters
PH = r"(?:%(?:\d+\$)?[@sdf]|\{\w+\})"
NUM = rf"(?:[$€£]?\d[\d,.]*|{PH})"
CUR = r"(?:AED|USD|SAR|EUR|GBP|KWD|QAR|BHD|OMR)"
UNIT = r"(?:%|(?:second|minute|hour|day|week|month|year|share|stock)s?\b|(?:min|sec|am|pm|MB|GB|KB)\b)"
MONTH = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?"
         r"|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\b")
ALWAYS = [
    rf"\b{CUR}( )(?={NUM})",
    rf"{NUM}( )(?={CUR}\b|{UNIT})",
    rf"\b\d{{1,2}}( )(?={MONTH})",
    rf"\b{MONTH}( )(?=\d)",
    r"\b[Ss]tep( )(?=\d)",
    r"\b(?:Face|Touch|Emirates)( )(?=ID\b)",
    r"\b(?:Apple|Google|Samsung)( )(?=Pay\b)",
    r"\S( )(?=[–—] )",
]
ABBR = re.compile(r"^(?:e\.g|i\.e|vs|approx|no|Mr|Ms|Mrs|Dr|St|(?:[A-Z]\.)*[A-Z])\.$", re.I)
SHORT = r"(?<![\w'’-])(?:the|and|for|up|a|an|I|of|to|in|on|at|by|or|as|is|if|we|my|no)( )(?=\S)"


def piece(s, i):
    """Length of the unbroken piece around the space at i, once joined."""
    left = s.rfind(" ", 0, i) + 1
    right = s.find(" ", i + 1)
    return (len(s) if right < 0 else right) - left


def join(s, i):
    return s[:i] + NB + s[i + 1:]


def line(s):
    if re.search(r"[\u0600-\u06ff]", s):
        return s
    for pattern in ALWAYS:
        s = re.sub(pattern, lambda m: m.group(0)[:-1] + NB, s)
    if len(s.split()) <= 3:
        return s
    # The end of the text first: a lone last word is the most visible.
    body = s.rstrip()
    i = max(body.rfind(" "), body.rfind(NB))
    if i > 0 and body[i] == " " and piece(body, i) <= MAX:
        s = join(s, i)
    # "a day." alone on a line still looks lonely: hold on to one more word.
    body = s.rstrip()
    i = body.rfind(" ")
    if i > 0 and len(body) - i - 1 < 8 and piece(body, i) <= MAX:
        s = join(s, i)
    for m in re.finditer(SHORT, s, re.I):
        i = m.start(1)
        if piece(s, i) <= MAX:
            s = join(s, i)
    return s


def split_sentences(text):
    """Start each sentence on a new line. Leaves "e.g. X", "vs. X" and "U.S. X" alone."""
    def cut(m):
        word = text[:m.start()].split()[-1]
        return m.group(0) if ABBR.search(word) else "\n"
    return re.sub(r"(?<=[.!?])[ \u00a0]+(?=[A-Z0-9{%“\"])", cut, text)


def fix(text, sentences=False):
    if sentences and not re.search(r"[\u0600-\u06ff]", text):
        text = split_sentences(text)
    return "\n".join(line(x) for x in text.split("\n"))


if __name__ == "__main__":
    args = sys.argv[1:]
    show = "--show" in args
    sentences = "--sentences" in args
    args = [a for a in args if a not in ("--show", "--sentences")]
    out = fix(" ".join(args) if args else sys.stdin.read().rstrip("\n"), sentences)
    print(out.replace(NB, "⍽") if show else out)
