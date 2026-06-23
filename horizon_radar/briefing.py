"""Assemble a daily briefing from news items, and render it."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Callable, Optional

from .model import NewsItem, dedupe
from .radar import Topic, cluster, rank

# Optional summariser: (Topic) -> short blurb. Default off (pure-stdlib).
Summarizer = Callable[[Topic], str]


@dataclass
class Briefing:
    title: str
    topics: list[Topic] = field(default_factory=list)
    total: int = 0


def build(items: list[NewsItem], *, interests: tuple[str, ...] = (),
          top: Optional[int] = None, max_per_topic: int = 5,
          title: str = "Daily briefing") -> Briefing:
    items = dedupe(items)
    ranked = rank(items, interests, top=top)
    ordered = [it for it, _ in ranked]
    topics = cluster(ordered)
    # keep each topic's items in ranked order, capped
    order = {it.key(): i for i, (it, _) in enumerate(ranked)}
    for t in topics:
        t.items.sort(key=lambda it: order.get(it.key(), 1_000_000))
        t.items = t.items[:max_per_topic]
    topics = [t for t in topics if t.items]
    return Briefing(title=title, topics=topics, total=len(ordered))


def to_markdown(b: Briefing, *, summarizer: Optional[Summarizer] = None) -> str:
    out: list[str] = []
    out.append(f"# 📡 {b.title}\n")
    out.append(f"{b.total} stories across {len(b.topics)} topics.\n")
    for t in b.topics:
        out.append(f"## {t.label} ({len(t.items)})\n")
        if summarizer is not None:
            try:
                blurb = summarizer(t)
                if blurb:
                    out.append(f"_{blurb}_\n")
            except Exception:
                pass
        for it in t.items:
            link = f"[{it.title}]({it.link})" if it.link else it.title
            src = f" — {it.source}" if it.source else ""
            out.append(f"- {link}{src}")
        out.append("")
    return "\n".join(out)


def to_json(b: Briefing) -> str:
    payload = {
        "title": b.title,
        "total": b.total,
        "topics": [
            {"label": t.label,
             "items": [{"title": it.title, "link": it.link, "source": it.source,
                        "published": it.published, "summary": it.summary}
                       for it in t.items]}
            for t in b.topics
        ],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)
