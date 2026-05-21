# Synthetic Research Tool Release Sync

[00:00] Aki (Project Lead): Goal: decide the v0.1 boundary for the public meeting intelligence pipeline and keep the example fully synthetic.
[00:01] Mina (Researcher): The transcript fixture should look like a research workflow meeting, but it must not include any real lab meeting, thesis note, advisor comment, or company discussion.
[00:02] Jordan (Engineer): The parser can support timestamped Markdown first. Audio transcription should stay as an adapter boundary for later because we do not want API credentials or recordings in the repo.
[00:03] Sam (Coordinator): What output formats do we need for the first release?
[00:04] Aki (Project Lead): Decision: keep the v0.1 demo transcript-only and document audio adapters as future work.
[00:05] Mina (Researcher): Action: Mina will add a synthetic transcript fixture by Friday.
[00:06] Jordan (Engineer): Action: Jordan will implement Markdown and JSON exporters by Friday.
[00:07] Sam (Coordinator): Action: Sam will review the README privacy boundary by Monday.
[00:08] Jordan (Engineer): Risk: role inference is heuristic, so the summary must show evidence and require manual review.
[00:09] Mina (Researcher): The context agent should preserve decisions and uncertainty without inventing missing experiment status.
[00:10] Aki (Project Lead): Decision: include validation that blocks local paths, credentials, real emails, phone numbers, and private workspace files.
[00:11] Sam (Coordinator): We also need a short follow-up draft, but it should be labeled as a draft rather than a final record.
