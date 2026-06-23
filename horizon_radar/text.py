"""Lightweight, dependency-free keyword extraction for ranking & clustering."""

from __future__ import annotations

import re
from collections import Counter

_WORD = re.compile(r"[A-Za-z][A-Za-z0-9'+-]{2,}")

_STOP = set("""
the a an and or but if then else for to of in on at by with from into over under
is are was were be been being am do does did have has had will would shall should
can could may might must this that these those it its as so not no yes new news
say says said report reports according amid via more most some any all what which
who when where how why about after before today week month year day time first
new latest update updates your you they them their our we us he she his her
""".split())


def tokens(text: str) -> list[str]:
    return [w.lower() for w in _WORD.findall(text or "")]


def keywords(text: str, n: int | None = None) -> list[str]:
    counts = Counter(w for w in tokens(text) if w not in _STOP)
    common = [w for w, _ in counts.most_common(n)] if n else [w for w, _ in counts.most_common()]
    return common


def keyword_set(text: str) -> set[str]:
    return {w for w in tokens(text) if w not in _STOP}
