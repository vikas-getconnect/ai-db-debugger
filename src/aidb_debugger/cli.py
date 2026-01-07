from __future__ import annotations

import argparse
import sys

from .pipeline import run_dry_run


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="aidb-debugger", description="Local AI DB debugger")
    sub = p.add_subparsers(dest="cmd", required=True)

    dr = sub.add_parser("dry-run", help="Run pipeline on local sample inputs")
    dr.add_argument("--telemetry", default="data/sample_telemetry.jsonl")
    dr.add_argument("--kb", default="data/sample_kb.md")
    dr.add_argument("--rules", default="src/aidb_debugger/rules/default_rules.yaml")
    dr.add_argument("--outdir", default="out")

    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.cmd == "dry-run":
        run_dry_run(
            telemetry_path=args.telemetry,
            kb_path=args.kb,
            rules_path=args.rules,
            outdir=args.outdir,
        )
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
