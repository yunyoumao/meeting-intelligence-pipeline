from __future__ import annotations

import re

from .models import ActionItem, Decision, MeetingSummary, Risk, Turn
from .roles import infer_participants


ACTION_RE = re.compile(
    r"Action:\s*(?P<owner>[A-Za-z][A-Za-z ._-]+?)\s+will\s+(?P<task>.+?)(?:\s+by\s+(?P<due>[^.]+))?\.?$",
    re.IGNORECASE,
)


def clean_directive(text: str, prefix: str) -> str:
    return re.sub(rf"^{prefix}:\s*", "", text, flags=re.IGNORECASE).strip().rstrip(".")


def context_agent(turns: list[Turn]) -> list[str]:
    context = []
    for turn in turns:
        lowered = turn.text.lower()
        if any(keyword in lowered for keyword in ["goal", "scope", "agenda", "v0.1", "release"]):
            context.append(f"{turn.text} ({turn.speaker}, {turn.timestamp})")
    return context[:5]


def decision_agent(turns: list[Turn]) -> list[Decision]:
    decisions = []
    for turn in turns:
        lowered = turn.text.lower()
        if lowered.startswith("decision:") or "agreed to" in lowered or "decided to" in lowered:
            decisions.append(
                Decision(
                    text=clean_directive(turn.text, "Decision"),
                    speaker=turn.speaker,
                    timestamp=turn.timestamp,
                )
            )
    return decisions


def action_agent(turns: list[Turn]) -> list[ActionItem]:
    items = []
    for turn in turns:
        match = ACTION_RE.search(turn.text)
        if match:
            items.append(
                ActionItem(
                    owner=match.group("owner").strip(),
                    task=match.group("task").strip().rstrip("."),
                    due=(match.group("due") or "Not specified").strip(),
                    source=f"{turn.speaker}, {turn.timestamp}",
                )
            )
        elif turn.text.lower().startswith("action:"):
            items.append(
                ActionItem(
                    owner=turn.speaker,
                    task=clean_directive(turn.text, "Action"),
                    due="Not specified",
                    source=f"{turn.speaker}, {turn.timestamp}",
                )
            )
    return items


def risk_agent(turns: list[Turn]) -> list[Risk]:
    risks = []
    risk_words = ["risk", "blocker", "uncertain", "limitation", "manual review", "cannot"]
    for turn in turns:
        lowered = turn.text.lower()
        if any(word in lowered for word in risk_words):
            risks.append(Risk(text=turn.text, speaker=turn.speaker, timestamp=turn.timestamp))
    return risks


def question_agent(turns: list[Turn]) -> list[str]:
    questions = []
    for turn in turns:
        if "?" in turn.text:
            questions.append(f"{turn.text} ({turn.speaker}, {turn.timestamp})")
    return questions


def follow_up_agent(title: str, actions: list[ActionItem], risks: list[Risk]) -> str:
    lines = [
        f"Subject: Follow-up: {title}",
        "",
        "Hi team,",
        "",
        "Here is the draft follow-up from the meeting.",
        "",
    ]
    if actions:
        lines.append("Action items:")
        for item in actions:
            due = f" Due: {item.due}." if item.due != "Not specified" else ""
            lines.append(f"- {item.owner}: {item.task}.{due}")
        lines.append("")
    if risks:
        lines.append("Items to review:")
        for risk in risks:
            lines.append(f"- {risk.text} ({risk.speaker}, {risk.timestamp})")
        lines.append("")
    lines.append("Please review the notes before sharing them as a final record.")
    return "\n".join(lines)


def run_agents(title: str, turns: list[Turn]) -> MeetingSummary:
    decisions = decision_agent(turns)
    actions = action_agent(turns)
    risks = risk_agent(turns)
    return MeetingSummary(
        title=title,
        participants=infer_participants(turns),
        context=context_agent(turns),
        decisions=decisions,
        action_items=actions,
        risks=risks,
        questions=question_agent(turns),
        follow_up_draft=follow_up_agent(title, actions, risks),
    )
