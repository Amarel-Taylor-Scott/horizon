"""Offline tests — parse RSS/Atom, dedup, rank, cluster, render. No network."""

from __future__ import annotations

import json
from pathlib import Path

from horizon_radar import (NewsItem, build, cluster, dedupe, from_json,
                           parse_atom, parse_feed, parse_rss, rank, to_json,
                           to_markdown)

EX = Path(__file__).resolve().parent.parent / "examples"
RSS = (EX / "sample_rss.xml").read_text(encoding="utf-8")
ATOM = (EX / "sample_atom.xml").read_text(encoding="utf-8")
ITEMS = (EX / "items.json").read_text(encoding="utf-8")


def test_parse_rss():
    items = parse_rss(RSS)
    assert len(items) == 2
    assert items[0].source == "AI Daily"
    assert items[0].link == "https://example.com/ai/agent-framework"
    assert items[0].epoch > 0
    assert "agents" in items[0].tags


def test_parse_atom():
    items = parse_atom(ATOM)
    assert len(items) == 2
    assert items[0].source == "Robotics Weekly"
    assert items[0].link == "https://example.org/robotics/package-sorting"
    assert items[0].epoch > 0


def test_parse_feed_autodetect():
    assert len(parse_feed(RSS)) == 2
    assert len(parse_feed(ATOM)) == 2


def test_dedupe():
    a = NewsItem(title="X", link="https://x")
    b = NewsItem(title="X (dup)", link="https://x")
    c = NewsItem(title="Y", link="https://y")
    assert len(dedupe([a, b, c])) == 2


def test_rank_prefers_recent_and_interesting():
    items = parse_rss(RSS) + parse_atom(ATOM)
    ranked = rank(items, ("agent",))
    # the most recent agent-related story should be at/near the top
    top_title = ranked[0][0].title.lower()
    assert "agent" in top_title or "robot" in top_title
    # scores are sorted descending
    scores = [s for _, s in ranked]
    assert scores == sorted(scores, reverse=True)


def test_cluster_groups_by_keyword():
    items = parse_rss(RSS) + parse_atom(ATOM)
    topics = cluster(items)
    labels = {t.label.lower() for t in topics}
    # "agent"/"agents" and "robotics"/"robot" themes should surface
    assert any("agent" in lbl for lbl in labels)
    # every item lands in exactly one topic
    assert sum(len(t.items) for t in topics) == len(items)


def test_build_and_render():
    items = from_json(ITEMS) + parse_rss(RSS) + parse_atom(ATOM)
    b = build(items, interests=("agent", "vision"), max_per_topic=3, title="Test brief")
    assert b.total == len(dedupe(items))
    md = to_markdown(b)
    assert "# 📡 Test brief" in md
    assert "## " in md  # at least one topic header
    assert "](http" in md  # links rendered
    data = json.loads(to_json(b))
    assert data["title"] == "Test brief"
    assert data["topics"]


def test_summarizer_hook():
    items = parse_rss(RSS)
    b = build(items)
    md = to_markdown(b, summarizer=lambda topic: f"{len(topic.items)} stories")
    assert "stories_" in md.replace(" ", "") or "stories" in md
