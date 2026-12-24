# Attribution and Prior Art

`feedbrief` (`horizon_radar`, first published under the name horizon) is an MIT-licensed, pure-stdlib Python library and CLI maintained by Taylor Scott Amarel (`@Amarel-Taylor-Scott`).

## Upstream Standards and Prior Art

- **RSS 2.0 Specification and Atom Syndication Format (RFC 4287)**: Feed formats parsed directly via Python's stdlib `xml.etree.ElementTree` with zero runtime dependencies.
- **Deterministic Offline Feed Aggregation**: Uses batch-relative recency normalization and greedy keyword-overlap clustering so briefing rankings remain reproducible without wall-clock drift or external API keys.

## Related Project

- [Horizon](https://github.com/Thysrael/Horizon) by Thysrael: an AI news radar with the name this project was first published under. MIT, Copyright (c) 2026 Thysrael. This is a separate program with its own code, not affiliated with or endorsed by that project.

## Ecosystem Links

- Local Multi-Silo Org Brain generator (`v0.8.0`): [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator)
- Free Teleion Labs Multi-Silo Org Brain and 0-100 Org Grader: [teleionlabs.com](https://teleionlabs.com/) | [app.teleionlabs.com/grader](https://app.teleionlabs.com/grader)

## License

MIT License. See [LICENSE](LICENSE).
