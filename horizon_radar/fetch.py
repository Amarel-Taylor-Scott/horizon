"""Optional: fetch live feeds over HTTP (stdlib urllib).

Enabled by the ``fetch`` extra (which is really just stdlib — the extra exists to
make the network dependency explicit). Reads a feeds file (one URL per line, '#'
comments allowed), downloads each, and parses RSS/Atom.
"""

from __future__ import annotations

from pathlib import Path

from .model import NewsItem, parse_feed


def fetch_url(url: str, timeout: float = 15.0) -> str:  # pragma: no cover - network
    import urllib.request
    req = urllib.request.Request(url, headers={"User-Agent": "horizon-radar/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_feeds(feeds_file: str | Path, timeout: float = 15.0) -> list[NewsItem]:  # pragma: no cover
    urls = []
    for line in Path(feeds_file).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            urls.append(line)
    items: list[NewsItem] = []
    for url in urls:
        try:
            items.extend(parse_feed(fetch_url(url, timeout), source=url))
        except Exception:
            continue
    return items
