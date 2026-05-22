# Meeting Intelligence Pipeline

Transcript-first meeting intelligence pipeline for turning meeting transcripts into role-aware summaries, decisions, action items, risks, and follow-up drafts.

It is designed as a public-safe reference project: no real meetings, no recordings, no API keys, and no private research or company content.

## What It Does

- Imports plain Markdown-style meeting transcripts.
- Parses timestamped speaker turns.
- Infers participant roles from explicit hints and meeting language.
- Runs deterministic "agent" modules for context, decisions, actions, risks, questions, and follow-up notes.
- Exports Markdown and JSON summaries.
- Includes synthetic examples and public asset validation.

The v0.1 action-item extractor is deliberately heuristic. It works best with explicit transcript language such as `Action: Mina will ... by Friday`; ambiguous or multilingual meeting notes still need manual review.

## Pipeline

```mermaid
flowchart LR
  A["Transcript / exported ASR text"] --> B["Turn parser"]
  B --> C["Role identifier"]
  C --> D["Context agent"]
  C --> E["Decision agent"]
  C --> F["Action agent"]
  C --> G["Risk agent"]
  D --> H["Markdown / JSON export"]
  E --> H
  F --> H
  G --> H
```

## Quick Start

```powershell
python -m meeting_intel examples\synthetic_research_sync\transcript.md --out examples\output\synthetic_research_sync_summary.md --json-out examples\output\synthetic_research_sync_summary.json
```

Run tests and validation:

```powershell
python -m unittest discover -s tests
python scripts\validate_public_assets.py
```

## Example

Input excerpt:

```text
[00:04] Aki (Project Lead): Decision: keep the v0.1 demo transcript-only and document audio adapters as future work.
[00:05] Mina (Researcher): Action: Mina will add a synthetic transcript fixture by Friday.
```

Output excerpt:

```text
## Decisions

- Keep the v0.1 demo transcript-only and document audio adapters as future work. (Aki, 00:04)

## Action Items

- Owner: Mina
  Task: add a synthetic transcript fixture
  Due: Friday
```

## Why Transcript-First?

Many real meeting systems fail at the privacy boundary. This v0.1 starts after transcription so the pipeline can be tested without recordings, cloud speech APIs, or private calls.

Audio transcription adapters can be added later as optional modules. They should read credentials from environment variables and never commit keys, recordings, or real transcripts.

## When Not To Use This

- Do not use this as a certified meeting record.
- Do not upload confidential meetings to public examples.
- Do not treat role inference as ground truth.
- Do not use the follow-up draft without manual review.

## Public-Safe Boundary

The checked-in example is synthetic. It does not represent a real lab meeting, company meeting, advisor discussion, thesis meeting, customer call, or unpublished project.

## Suggested GitHub Topics

```text
meeting-notes
transcription
agent-workflow
python
research-tools
productivity
local-first
summarization
automation
markdown
```
