from __future__ import annotations

import re
from pathlib import Path

from .models import Turn


TURN_RE = re.compile(
    r"^\[(?P<timestamp>[0-9:.\- ]+)\]\s+"
    r"(?P<speaker>[^(:]+?)"
    r"(?:\s+\((?P<role>[^)]+)\))?"
    r":\s+(?P<text>.+)$"
)


def parse_transcript(path: Path) -> tuple[str, list[Turn]]:
    title = path.stem.replace("_", " ").replace("-", " ").title()
    turns: list[Turn] = []
    current_index: int | None = None

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("# "):
            title = line[2:].strip()
            continue
        if line.startswith("#"):
            continue

        match = TURN_RE.match(line)
        if match:
            turns.append(
                Turn(
                    timestamp=match.group("timestamp").strip(),
                    speaker=match.group("speaker").strip(),
                    role_hint=(match.group("role") or "").strip(),
                    text=match.group("text").strip(),
                )
            )
            current_index = len(turns) - 1
            continue

        if current_index is not None:
            prior = turns[current_index]
            turns[current_index] = Turn(
                timestamp=prior.timestamp,
                speaker=prior.speaker,
                role_hint=prior.role_hint,
                text=f"{prior.text} {line}",
            )

    if not turns:
        raise ValueError(f"No timestamped turns found in {path}")
    return title, turns
