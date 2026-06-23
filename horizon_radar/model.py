"""News item model + RSS/Atom parsers (stdlib xml.etree, no network).

Parses both RSS 2.0 and Atom feeds into a common ``NewsItem``. Publication dates
(RFC-822 for RSS, ISO-8601 for Atom) are parsed to epoch seconds so items can be
ranked by recency *relative to the batch* — no wall-clock needed, so results are
deterministic and offline-testable.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from email.utils import parsedate_to_datetime
from datetime import datetime
from xml.etree import ElementTree as ET

_ATOM = "{http://www.w3.org/2005/Atom}"


def parse_date(value: str) -> float:
    """Best-effort parse of an RSS/Atom date string to epoch seconds (0 if unknown)."""
    value = (value or "").strip()
    if not value:
        return 0.0
    # ISO-8601 (Atom)
    try:
        iso = value.replace("Z", "+00:00")
        return datetime.fromisoformat(iso).timestamp()
    except Exception:
        pass
    # RFC-822 (RSS)
    try:
        return parsedate_to_datetime(value).timestamp()
    except Exception:
        return 0.0


@dataclass
class NewsItem:
    title: str
    summary: str = ""
    link: str = ""
    source: str = ""
    published: str = ""          # raw date string as found in the feed
    tags: tuple[str, ...] = field(default_factory=tuple)

    @property
    def epoch(self) -> float:
        return parse_date(self.published)

    def key(self) -> str:
        return (self.link or self.title).strip().lower()


def _text(el) -> str:
    return (el.text or "").strip() if el is not None else ""


def parse_rss(xml_text: str, source: str = "") -> list[NewsItem]:
    root = ET.fromstring(xml_text)
    channel = root.find("channel")
    if channel is None:
        return []
    src = source or _text(channel.find("title"))
    items: list[NewsItem] = []
    for it in channel.findall("item"):
        tags = tuple(_text(c) for c in it.findall("category") if _text(c))
        items.append(NewsItem(
            title=_text(it.find("title")),
            summary=_text(it.find("description")),
            link=_text(it.find("link")),
            source=src,
            published=_text(it.find("pubDate")),
            tags=tags,
        ))
    return [i for i in items if i.title]


def parse_atom(xml_text: str, source: str = "") -> list[NewsItem]:
    root = ET.fromstring(xml_text)
    src = source or _text(root.find(f"{_ATOM}title"))
    items: list[NewsItem] = []
    for e in root.findall(f"{_ATOM}entry"):
        link = ""
        for ln in e.findall(f"{_ATOM}link"):
            rel = ln.get("rel", "alternate")
            if rel == "alternate" or not link:
                link = ln.get("href", "")
            if rel == "alternate":
                break
        summary = _text(e.find(f"{_ATOM}summary")) or _text(e.find(f"{_ATOM}content"))
        published = _text(e.find(f"{_ATOM}updated")) or _text(e.find(f"{_ATOM}published"))
        tags = tuple(c.get("term", "") for c in e.findall(f"{_ATOM}category") if c.get("term"))
        items.append(NewsItem(
            title=_text(e.find(f"{_ATOM}title")),
            summary=summary, link=link, source=src, published=published, tags=tags,
        ))
    return [i for i in items if i.title]


def parse_feed(xml_text: str, source: str = "") -> list[NewsItem]:
    root = ET.fromstring(xml_text)
    tag = root.tag.lower()
    if tag.endswith("feed"):
        return parse_atom(xml_text, source)
    return parse_rss(xml_text, source)


def from_json(text: str) -> list[NewsItem]:
    data = json.loads(text)
    rows = data["items"] if isinstance(data, dict) and "items" in data else data
    out: list[NewsItem] = []
    for r in rows:
        out.append(NewsItem(
            title=str(r.get("title", "")),
            summary=str(r.get("summary", r.get("description", ""))),
            link=str(r.get("link", r.get("url", ""))),
            source=str(r.get("source", "")),
            published=str(r.get("published", r.get("date", ""))),
            tags=tuple(r.get("tags", []) or []),
        ))
    return [i for i in out if i.title]


def dedupe(items: list[NewsItem]) -> list[NewsItem]:
    seen: set[str] = set()
    out: list[NewsItem] = []
    for it in items:
        k = it.key()
        if k in seen:
            continue
        seen.add(k)
        out.append(it)
    return out
