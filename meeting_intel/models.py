from __future__ import annotations

from dataclasses import asdict, dataclass, field


@dataclass(frozen=True)
class Turn:
    timestamp: str
    speaker: str
    text: str
    role_hint: str = ""


@dataclass(frozen=True)
class Participant:
    name: str
    role: str
    evidence: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Decision:
    text: str
    speaker: str
    timestamp: str


@dataclass(frozen=True)
class ActionItem:
    owner: str
    task: str
    due: str
    source: str


@dataclass(frozen=True)
class Risk:
    text: str
    speaker: str
    timestamp: str


@dataclass(frozen=True)
class MeetingSummary:
    title: str
    participants: list[Participant]
    context: list[str]
    decisions: list[Decision]
    action_items: list[ActionItem]
    risks: list[Risk]
    questions: list[str]
    follow_up_draft: str

    def to_dict(self) -> dict:
        return asdict(self)
