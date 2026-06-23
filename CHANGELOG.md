# Changelog

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-06-22

### Added
- RSS 2.0 + Atom parsers (stdlib xml.etree) into a common NewsItem; JSON loader.
- Dedupe; recency-relative-to-batch + interest-keyword ranking; greedy keyword
  topic clustering.
- Markdown + JSON daily briefing; optional LLM topic-summary hook.
- Optional live feed fetching via the `[fetch]` path (stdlib urllib).
- `horizon` CLI: `brief` (--items/--feed/--feeds), `version`. 8 offline tests + CI.
