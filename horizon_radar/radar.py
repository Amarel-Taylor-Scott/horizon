"""Rank items by recency + interest, and cluster them into topic groups."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

from .model import NewsItem
from .text import keyword_set, keywords


def _recency_norms(items: list[NewsItem]) -> dict[str, float]:
    """Map item.key() -> recency in [0,1], newest = 1, relative to the batch."""
    epochs = [it.epoch for it in items]
    known = [e for e in epochs if e > 0]
    if not known:
        return {it.key(): 0.5 for it in items}
    lo, hi = min(known), max(known)
    span = (hi - lo) or 1.0
    out = {}
    for it in items:
        out[it.key()] = (it.epoch - lo) / span if it.epoch > 0 else 0.0
    return out


def score(item: NewsItem, interests: tuple[str, ...], recency: float) -> float:
    text = f"{item.title} {item.summary} {' '.join(item.tags)}".lower()
    hits = sum(1 for k in interests if k.lower() in text)
    return round(2.0 * hits + 3.0 * recency, 3)


def rank(items: list[NewsItem], interests: tuple[str, ...] = (),
         *, top: int | None = None) -> list[tuple[NewsItem, float]]:
    rec = _recency_norms(items)
    scored = sorted(((it, score(it, interests, rec[it.key()])) for it in items),
                    key=lambda x: x[1], reverse=True)
    return scored[:top] if top else scored


@dataclass
class Topic:
    label: str
    items: list[NewsItem] = field(default_factory=list)


def cluster(items: list[NewsItem], *, min_shared: int = 2) -> list[Topic]:
    """Greedy topic clustering: repeatedly group items sharing the most common keyword."""
    remaining = list(items)
    item_kw = {id(it): keyword_set(f"{it.title} {it.summary}") for it in items}
    topics: list[Topic] = []

    while remaining:
        counts: Counter = Counter()
        for it in remaining:
            counts.update(item_kw[id(it)])
        if not counts:
            break
        kw, freq = counts.most_common(1)[0]
        if freq < min_shared:
            break
        grouped = [it for it in remaining if kw in item_kw[id(it)]]
        topics.append(Topic(label=kw.title(), items=grouped))
        keep = [it for it in remaining if kw not in item_kw[id(it)]]
        remaining = keep

    if remaining:
        topics.append(Topic(label="Other", items=remaining))
    return topics
