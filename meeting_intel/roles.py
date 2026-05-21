from __future__ import annotations

from collections import Counter, defaultdict

from .models import Participant, Turn


ROLE_KEYWORDS = {
    "Project Lead": ["decision", "scope", "release", "priority", "approve"],
    "Researcher": ["experiment", "method", "paper", "dataset", "analysis"],
    "Engineer": ["script", "pipeline", "parser", "export", "implementation"],
    "Coordinator": ["timeline", "due", "schedule", "follow-up", "owner"],
}


def append_unique(items: list[str], value: str) -> None:
    if value not in items:
        items.append(value)


def normalize_role(role_hint: str) -> str:
    hint = role_hint.strip().lower()
    if not hint:
        return ""
    if hint in {"pi", "lead", "project lead", "chair"}:
        return "Project Lead"
    if hint in {"student", "researcher", "phd"}:
        return "Researcher"
    if hint in {"engineer", "developer"}:
        return "Engineer"
    if hint in {"pm", "coordinator", "manager"}:
        return "Coordinator"
    return role_hint.strip().title()


def infer_participants(turns: list[Turn]) -> list[Participant]:
    explicit: dict[str, str] = {}
    scores: dict[str, Counter[str]] = defaultdict(Counter)
    evidence: dict[str, list[str]] = defaultdict(list)

    for turn in turns:
        if turn.role_hint:
            role = normalize_role(turn.role_hint)
            explicit[turn.speaker] = role
            append_unique(evidence[turn.speaker], f"explicit role hint: {turn.role_hint}")

        lowered = turn.text.lower()
        for role, keywords in ROLE_KEYWORDS.items():
            hits = [keyword for keyword in keywords if keyword in lowered]
            if hits:
                scores[turn.speaker][role] += len(hits)
                append_unique(evidence[turn.speaker], f"language cue: {', '.join(hits[:3])}")

    participants = []
    for speaker in sorted({turn.speaker for turn in turns}):
        role = explicit.get(speaker)
        if not role:
            role = scores[speaker].most_common(1)[0][0] if scores[speaker] else "Participant"
        participants.append(Participant(name=speaker, role=role, evidence=evidence[speaker][:3]))
    return participants
