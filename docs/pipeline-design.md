# Pipeline Design

The v0.1 design is intentionally deterministic:

1. Parse timestamped transcript turns.
2. Infer participant roles from explicit hints and language cues.
3. Run separate analysis modules:
   - context agent
   - decision agent
   - action agent
   - risk agent
   - question agent
   - follow-up draft agent
4. Export Markdown and JSON.

This structure mirrors a multi-agent workflow without requiring a cloud LLM. It is easier to test, safer to publish, and suitable for later replacement with optional model adapters.

## Adapter Boundary

Transcription is treated as an input boundary in v0.1. The pipeline accepts exported text from any transcription tool as long as it can be converted into timestamped speaker turns.

Future adapters can support SRT, WebVTT, or ASR APIs, but they should never commit recordings, raw private transcripts, or credentials.
