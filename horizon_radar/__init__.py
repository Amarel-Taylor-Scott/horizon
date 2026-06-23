"""horizon — an AI news-radar that turns feeds into a ranked, clustered daily briefing."""

from __future__ import annotations

from .__version__ import __version__
from .briefing import Briefing, build, to_json, to_markdown
from .model import (NewsItem, dedupe, from_json, parse_atom, parse_feed,
                    parse_rss, parse_date)
from .radar import Topic, cluster, rank, score

__all__ = [
    "__version__",
    "NewsItem", "parse_rss", "parse_atom", "parse_feed", "from_json", "dedupe", "parse_date",
    "rank", "score", "cluster", "Topic",
    "build", "Briefing", "to_markdown", "to_json",
]
