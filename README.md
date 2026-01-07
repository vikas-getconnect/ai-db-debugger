# ai-db-debugger

Local, offline “dry-run” debugger for AI-assisted database agents.

This repo scaffolds a minimal CLI (`aidb-debugger`) that reads sample telemetry + a small knowledge base from `data/`, runs a simple rules-based pipeline, and writes reports to `out/report.md` and `out/report.json`.

## Quickstart

```bash
make dry-run
```

Artifacts:
- `out/report.md`
- `out/report.json`

## CLI

```bash
aidb-debugger dry-run --telemetry data/sample_telemetry.jsonl --kb data/sample_kb.md --rules src/aidb_debugger/rules/default_rules.yaml --outdir out
```

## Project layout

- `src/aidb_debugger/cli.py` – CLI entrypoint
- `src/aidb_debugger/pipeline.py` – orchestration
- `src/aidb_debugger/telemetry.py` – JSONL telemetry loader
- `src/aidb_debugger/retrieval.py` – tiny local “retriever” over KB markdown
- `src/aidb_debugger/detectors.py` – rule-based detectors
- `src/aidb_debugger/report.py` – report writers
- `data/` – local sample inputs

## Notes

- No network calls.
- Uses only the bundled sample inputs for `make dry-run`.
