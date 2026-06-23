# Contributing

Thanks for helping improve **horizon**!

## Dev setup

```bash
pip install -e ".[dev]"
pytest -q                    # runs fully offline on bundled RSS/Atom/JSON fixtures
```

## Where things live

- **Feed parsing / model** -> `horizon_radar/model.py`
- **Keywords** -> `horizon_radar/text.py`
- **Rank & cluster** -> `horizon_radar/radar.py`
- **Briefing assembly + render** -> `horizon_radar/briefing.py`
- **Live fetch (optional)** -> `horizon_radar/fetch.py`

Keep the core dependency-free and deterministic (recency is relative to the batch,
not wall-clock). Live fetching stays optional.

## Quality bar

- Add/extend tests against the bundled fixtures; `pytest -q` passes.
- `python -m compileall horizon_radar` is clean.
