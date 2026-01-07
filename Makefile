.PHONY: dry-run

dry-run:
	python -m aidb_debugger.cli dry-run \
		--telemetry data/sample_telemetry.jsonl \
		--kb data/sample_kb.md \
		--rules src/aidb_debugger/rules/default_rules.yaml \
		--outdir out
