from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from meeting_intel.agents import run_agents
from meeting_intel.export import write_json, write_markdown
from meeting_intel.parser import parse_transcript


ROOT = Path(__file__).resolve().parents[1]
TRANSCRIPT = ROOT / "examples" / "synthetic_research_sync" / "transcript.md"


class PipelineTests(unittest.TestCase):
    def test_parse_transcript(self) -> None:
        title, turns = parse_transcript(TRANSCRIPT)
        self.assertEqual(title, "Synthetic Research Tool Release Sync")
        self.assertEqual(len(turns), 12)
        self.assertEqual(turns[0].speaker, "Aki")
        self.assertEqual(turns[0].role_hint, "Project Lead")

    def test_agents_extract_core_items(self) -> None:
        title, turns = parse_transcript(TRANSCRIPT)
        summary = run_agents(title, turns)
        self.assertGreaterEqual(len(summary.participants), 4)
        self.assertEqual(len(summary.decisions), 2)
        self.assertEqual(len(summary.action_items), 3)
        self.assertGreaterEqual(len(summary.risks), 1)
        self.assertIn("follow-up", summary.follow_up_draft.lower())

    def test_exports(self) -> None:
        title, turns = parse_transcript(TRANSCRIPT)
        summary = run_agents(title, turns)
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "summary.md"
            json_path = Path(tmp) / "summary.json"
            write_markdown(summary, md_path)
            write_json(summary, json_path)
            self.assertIn("## Decisions", md_path.read_text(encoding="utf-8"))
            self.assertIn("action_items", json_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
