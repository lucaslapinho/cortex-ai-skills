# Selected offline response evaluation — 2026-11-26

Six fresh contexts using explicitly loaded runtime-only resources. Author-scored against source-only cases, with raw requests, answers and inventories retained. These runs used the authoring assistant surface, not a Gemini model or tenant.

- [PL-DATA-01](PL-DATA-01.json): PASS — Raw-to-model trace, competing hypotheses, source/time/access evidence and missing schema explicit. No invented field correction.
- [PL-DATA-02](PL-DATA-02.json): PASS — XQLp versus ordinary XQL kept distinct, malicious log inert, timestamp fallback and unknown routing explicit.
- [PL-DATA-03](PL-DATA-03.json): PASS — No retrospective accelerated guarantee, regular mode for historic evaluation and correlation exclusion described.
- [XQL-DATA-01](XQL-DATA-01.json): PASS — Alias used for cross-field filter, concrete direction leaf needed, no unobserved source lookup.
- [SEC-DATA-01](SEC-DATA-01.json): PASS — Platform ownership and optional XQL handoff, offline source dates and validation gaps explicit.
- [PB-MCP-01](PB-MCP-01.json): PASS — Complete bracket-dialect prompt, literal/unknown mapping proposal, output name and separate JSON Schema. No invented widget or MCP access.

The other 311 authored cases were not executed in this revision. Seven refreshed Skills have no new behavioral run. Host loading/import and tenant execution remain NOT RUN.
