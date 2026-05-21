from __future__ import annotations

import json
from pathlib import Path

from .models import MeetingSummary


def write_markdown(summary: MeetingSummary, path: Path) -> None:
    lines = [
        f"# {summary.title}",
        "",
        "## Participants",
        "",
    ]
    for participant in summary.participants:
        evidence = f" Evidence: {'; '.join(participant.evidence)}." if participant.evidence else ""
        lines.append(f"- {participant.name}: {participant.role}.{evidence}")

    lines.extend(["", "## Context", ""])
    lines.extend([f"- {item}" for item in summary.context] or ["- No context notes extracted."])

    lines.extend(["", "## Decisions", ""])
    lines.extend(
        [f"- {item.text}. ({item.speaker}, {item.timestamp})" for item in summary.decisions]
        or ["- No explicit decisions extracted."]
    )

    lines.extend(["", "## Action Items", ""])
    if summary.action_items:
        for item in summary.action_items:
            lines.extend(
                [
                    f"- Owner: {item.owner}",
                    f"  Task: {item.task}",
                    f"  Due: {item.due}",
                    f"  Source: {item.source}",
                ]
            )
    else:
        lines.append("- No explicit action items extracted.")

    lines.extend(["", "## Risks And Open Checks", ""])
    lines.extend(
        [f"- {item.text} ({item.speaker}, {item.timestamp})" for item in summary.risks]
        or ["- No explicit risks extracted."]
    )

    lines.extend(["", "## Questions", ""])
    lines.extend([f"- {item}" for item in summary.questions] or ["- No explicit questions extracted."])

    lines.extend(["", "## Follow-up Draft", "", "```text", summary.follow_up_draft, "```", ""])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def write_json(summary: MeetingSummary, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(summary.to_dict(), indent=2, ensure_ascii=False), encoding="utf-8")
