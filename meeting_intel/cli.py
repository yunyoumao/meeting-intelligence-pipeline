from __future__ import annotations

import argparse
from pathlib import Path

from .agents import run_agents
from .export import write_json, write_markdown
from .parser import parse_transcript


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate role-aware meeting notes from a transcript.")
    parser.add_argument("transcript", type=Path, help="Markdown-style transcript file.")
    parser.add_argument("--out", type=Path, default=Path("meeting-summary.md"), help="Markdown output path.")
    parser.add_argument("--json-out", type=Path, help="Optional JSON output path.")
    parser.add_argument("--title", help="Override the transcript title.")
    args = parser.parse_args(argv)

    title, turns = parse_transcript(args.transcript)
    if args.title:
        title = args.title
    summary = run_agents(title, turns)

    write_markdown(summary, args.out)
    if args.json_out:
        write_json(summary, args.json_out)

    print(f"Wrote {args.out}")
    if args.json_out:
        print(f"Wrote {args.json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
