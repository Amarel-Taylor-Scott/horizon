"""horizon CLI — build an AI news-radar daily briefing."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .__version__ import __version__
from .briefing import build, to_json, to_markdown
from .model import from_json, parse_feed


def _interests(arg: str) -> tuple[str, ...]:
    return tuple(s.strip() for s in arg.split(",") if s.strip()) if arg else ()


def cmd_brief(args: argparse.Namespace) -> int:
    items = []
    if args.items:
        items = from_json(Path(args.items).read_text(encoding="utf-8"))
    elif args.feed:
        items = parse_feed(Path(args.feed).read_text(encoding="utf-8"))
    elif args.feeds:
        try:
            from .fetch import fetch_feeds
        except Exception:  # pragma: no cover
            print("Fetching needs the [fetch] extra.", file=sys.stderr)
            return 2
        items = fetch_feeds(args.feeds)
    else:
        print("Provide --items, --feed, or --feeds.", file=sys.stderr)
        return 2

    b = build(items, interests=_interests(args.interests), top=args.top,
              max_per_topic=args.max_per_topic, title=args.title)
    text = to_json(b) if args.json else to_markdown(b)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
        print(f"Wrote {args.out} ({b.total} stories)")
    else:
        print(text)
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"horizon {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="horizon",
                                description="AI news-radar — turn feeds into a ranked, clustered daily briefing")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pb = sub.add_parser("brief", help="Build a briefing from items.json / a feed XML / feeds list")
    src = pb.add_mutually_exclusive_group()
    src.add_argument("--items", help="Path to items.json (offline)")
    src.add_argument("--feed", help="Path to a single RSS/Atom XML file (offline)")
    src.add_argument("--feeds", help="Path to a feeds.txt of URLs (needs [fetch] extra)")
    pb.add_argument("--interests", default="", help="Comma-separated interest keywords")
    pb.add_argument("--top", type=int, default=None, help="Keep only the top N stories overall")
    pb.add_argument("--max-per-topic", type=int, default=5, help="Max stories shown per topic")
    pb.add_argument("--title", default="Daily briefing", help="Briefing title")
    pb.add_argument("--json", action="store_true", help="Emit JSON instead of Markdown")
    pb.add_argument("--out", default="", help="Write the briefing to this path")
    pb.set_defaults(func=cmd_brief)

    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
