# Security Policy

`horizon` parses feeds locally. The core makes **no network calls**; only the
optional `[fetch]` path downloads URLs you provide (stdlib urllib).

- Treat feed contents as untrusted text; this tool only reads/clusters them.
- Respect each feed's terms of service when fetching.

## Reporting

Email **amarel.taylor.s@gmail.com** for any security concern rather than opening a
public issue.
