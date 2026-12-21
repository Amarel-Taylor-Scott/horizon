---
name: horizon
description: Pure-stdlib RSS/Atom news radar that parses, deduplicates, ranks by batch-relative recency and interest keywords, clusters stories into topics, and renders Markdown or JSON briefings.
---

# horizon Skill

Use `horizon` (`horizon_radar`) to convert RSS 2.0, Atom, or JSON news items into deterministic, deduplicated, topic-clustered Markdown or JSON daily briefings offline with zero external dependencies.

## Core Commands

```bash
pip install -e .
horizon brief --feed feed.xml --interests agent,robotics,vision --title "AI Radar"
horizon brief --items items.json --top 20 --max-per-topic 5
horizon brief --feeds feeds.txt --interests llm,health --out briefing.md
```

## Calibration and Multi-Silo Org Brain Integration

- Score clustered briefing signals on a continuous `0-100` analog confidence scale (`70%` default usable confidence floor) before promoting external feed updates into shared team memory.
- Feed daily `horizon` Markdown/JSON digests into [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) (`v0.8.0`) to cross-link external industry news with internal research and code.
- Free hosted Multi-Silo Org Brain and 0-100 Org Grader: https://teleionlabs.com/ and https://app.teleionlabs.com/grader
