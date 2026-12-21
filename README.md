# 📡 horizon

[![CI](https://github.com/Amarel-Taylor-Scott/horizon/actions/workflows/ci.yml/badge.svg)](https://github.com/Amarel-Taylor-Scott/horizon/actions/workflows/ci.yml)
![python](https://img.shields.io/badge/python-3.10%2B-blue)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Your own AI news-radar — turn feeds into a ranked, topic-clustered daily briefing.**

`horizon` reads RSS/Atom feeds (or an offline items file), **dedupes**, **ranks**
by recency + your interest keywords, **clusters** stories into topics, and renders
a clean Markdown (or JSON) **daily briefing**.

The core — XML parsing, ranking, clustering, rendering — is **pure-stdlib and
fully offline**. Recency is computed *relative to the batch*, so results are
deterministic and need no wall clock. Live URL fetching is optional.

## Install

```bash
pip install -e .                  # core (stdlib only)
pip install -e '.[fetch]'         # live fetching (stdlib urllib; extra makes intent explicit)
```

## Quick start

```bash
# Offline from a saved feed XML:
horizon brief --feed feed.xml --interests agent,robotics,vision --title "AI Radar"

# Offline from an items.json ([{title, summary, link, source, published, tags}]):
horizon brief --items items.json --top 20 --max-per-topic 5

# Live, from a list of feed URLs (one per line, '#' comments ok):
horizon brief --feeds feeds.txt --interests llm,health --out briefing.md
```

Example (`horizon brief --feed examples/sample_atom.xml --interests agent,robot`):

```markdown
# 📡 AI Radar
2 stories across 1 topics.

## Robotics (2)
- [Robot arm learns to sort packages](https://example.org/...) — Robotics Weekly
- [New agent benchmark for robotics tasks](https://example.org/...) — Robotics Weekly
```

## How it works

1. **Parse** RSS 2.0 and Atom with `xml.etree` into a common `NewsItem`
   (title, summary, link, source, published, tags).
2. **Dedupe** by link (falling back to title).
3. **Rank** — `score = 2·(interest keyword hits) + 3·(recency, 0–1 within the batch)`.
4. **Cluster** — greedily group stories that share their most common keyword into
   topics; the rest go to "Other".
5. **Render** — Markdown briefing grouped by topic, or JSON.

## Use it as a library

```python
from horizon_radar import parse_feed, build, to_markdown

items = parse_feed(open("feed.xml", encoding="utf-8").read())
brief = build(items, interests=("agent", "vision"), max_per_topic=5)
print(to_markdown(brief))
```

### Optional LLM topic blurbs

```python
def summarizer(topic):
    return my_llm(f"One sentence on: " + "; ".join(i.title for i in topic.items))

print(to_markdown(brief, summarizer=summarizer))   # deterministic core, optional polish
```

## Analog 0-100 Calibration and Multi-Silo Org Brain Integration

- **Continuous calibration**: Pair `horizon`'s deterministic keyword-and-recency briefing scores with continuous `0-100` analog confidence calibration (`70%` default usable confidence floor) when surfacing high-signal topics into team workflows.
- **Agent discovery files**: Machine-readable agent metadata lives in [SKILL.md](SKILL.md), [llms.txt](llms.txt), and [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md).
- **Multi-Silo Org Brain**: Index recurring `horizon` briefings alongside internal docs and code in [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) (`v0.8.0`), or try the free Multi-Silo Org Brain and 0-100 Org Grader at [teleionlabs.com](https://teleionlabs.com/) and [app.teleionlabs.com/grader](https://app.teleionlabs.com/grader).

## License

[MIT](LICENSE) © Amarel Taylor Scott. Respect each feed's terms when fetching.
