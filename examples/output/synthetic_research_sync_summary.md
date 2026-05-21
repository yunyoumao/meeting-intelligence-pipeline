# Synthetic Research Tool Release Sync

## Participants

- Aki: Project Lead. Evidence: explicit role hint: Project Lead; language cue: pipeline; language cue: decision.
- Jordan: Engineer. Evidence: explicit role hint: Engineer; language cue: script, parser; language cue: export.
- Mina: Researcher. Evidence: explicit role hint: Researcher; language cue: script; language cue: decision.
- Sam: Coordinator. Evidence: explicit role hint: Coordinator; language cue: release; language cue: follow-up.

## Context

- Goal: decide the v0.1 boundary for the public meeting intelligence pipeline and keep the example fully synthetic. (Aki, 00:00)
- What output formats do we need for the first release? (Sam, 00:03)
- Decision: keep the v0.1 demo transcript-only and document audio adapters as future work. (Aki, 00:04)

## Decisions

- keep the v0.1 demo transcript-only and document audio adapters as future work. (Aki, 00:04)
- include validation that blocks local paths, credentials, real emails, phone numbers, and private workspace files. (Aki, 00:10)

## Action Items

- Owner: Mina
  Task: add a synthetic transcript fixture
  Due: Friday
  Source: Mina, 00:05
- Owner: Jordan
  Task: implement Markdown and JSON exporters
  Due: Friday
  Source: Jordan, 00:06
- Owner: Sam
  Task: review the README privacy boundary
  Due: Monday
  Source: Sam, 00:07

## Risks And Open Checks

- Risk: role inference is heuristic, so the summary must show evidence and require manual review. (Jordan, 00:08)
- The context agent should preserve decisions and uncertainty without inventing missing experiment status. (Mina, 00:09)

## Questions

- What output formats do we need for the first release? (Sam, 00:03)

## Follow-up Draft

```text
Subject: Follow-up: Synthetic Research Tool Release Sync

Hi team,

Here is the draft follow-up from the meeting.

Action items:
- Mina: add a synthetic transcript fixture. Due: Friday.
- Jordan: implement Markdown and JSON exporters. Due: Friday.
- Sam: review the README privacy boundary. Due: Monday.

Items to review:
- Risk: role inference is heuristic, so the summary must show evidence and require manual review. (Jordan, 00:08)
- The context agent should preserve decisions and uncertainty without inventing missing experiment status. (Mina, 00:09)

Please review the notes before sharing them as a final record.
```
