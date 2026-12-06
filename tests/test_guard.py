"""Tests of the tutor's keys guard: sample hook inputs on stdin, exit codes checked.

Exit 2 blocks a tool call and exit 0 lets it go ahead. Nothing here calls Claude.
"""
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

TUTOR = Path(__file__).resolve().parents[1] / "tutor"
SCRIPT = TUTOR / ".claude" / "hooks" / "keys_guard.py"
BLOCKED, ALLOWED = 2, 0


def run_guard(stdin):
    return subprocess.run(
        [sys.executable, str(SCRIPT)],
        input=stdin,
        capture_output=True,
        text=True,
        env={**os.environ, "CLAUDE_PROJECT_DIR": str(TUTOR)},
        timeout=30,
    )


class KeysGuardTest(unittest.TestCase):
    def check(self, expected, tool, args, agent=None):
        data = {"tool_name": tool, "tool_input": args, "cwd": str(TUTOR)}
        if agent:
            data.update(agent_type=agent, agent_id="test-agent")
        result = run_guard(json.dumps(data))
        with self.subTest(tool=tool, args=args, agent=agent):
            self.assertEqual(result.returncode, expected, result.stderr)
            if expected == BLOCKED:
                self.assertIn("Blocked", result.stderr)

    def test_main_conversation_cannot_read_a_key(self):
        for path in ("keys/0001.json", "./keys/0001.json", "lessons/../keys/0001.json",
                     str(TUTOR / "keys" / "0001.json")):
            self.check(BLOCKED, "Read", {"file_path": path})

    def test_main_conversation_cannot_grep_keys(self):
        self.check(BLOCKED, "Grep", {"pattern": "answer", "path": "keys"})
        self.check(BLOCKED, "Grep", {"pattern": "answer", "glob": "keys/*.json"})
        # No path means the whole workspace, which holds keys/.
        self.check(BLOCKED, "Grep", {"pattern": "answer"})

    def test_main_conversation_cannot_glob_keys(self):
        self.check(BLOCKED, "Glob", {"pattern": "keys/*.json"})
        self.check(BLOCKED, "Glob", {"pattern": "*.json", "path": "keys"})

    def test_main_conversation_cannot_reach_keys_by_shell(self):
        for command in ("cat keys/0001.json", "grep -r answer ."):
            self.check(BLOCKED, "Bash", {"command": command})
        for command in ("Get-Content keys/0001.json", "Get-Content keys\\0001.json"):
            self.check(BLOCKED, "PowerShell", {"command": command})

    def test_grader_can_read_keys(self):
        self.check(ALLOWED, "Read", {"file_path": "keys/0001.json"}, agent="grader")
        self.check(ALLOWED, "Grep", {"pattern": "answer", "path": "keys"}, agent="grader")

    def test_other_subagents_cannot_read_keys(self):
        for agent in ("grade-reviewer", "quiz-reviewer", "lesson-reviewer"):
            self.check(BLOCKED, "Read", {"file_path": "keys/0001.json"}, agent=agent)

    def test_draft_keys_are_for_the_quiz_reviewer_and_grader_only(self):
        read = {"file_path": "drafts/0002-key.json"}
        self.check(BLOCKED, "Read", read)
        self.check(BLOCKED, "Read", read, agent="grade-reviewer")
        self.check(BLOCKED, "Grep", {"pattern": "answer", "path": "drafts"})
        self.check(BLOCKED, "Bash", {"command": "cat drafts/0002-key.json"})
        self.check(BLOCKED, "PowerShell", {"command": "Get-Content drafts\\*.json"})
        self.check(ALLOWED, "Read", read, agent="quiz-reviewer")
        self.check(ALLOWED, "Read", read, agent="grader")
        # Other drafts stay readable.
        self.check(ALLOWED, "Read", {"file_path": "drafts/0002-quiz.json"})

    def test_other_reads_still_work(self):
        self.check(ALLOWED, "Read", {"file_path": "quizzes/0001.json"})
        self.check(ALLOWED, "Read", {"file_path": "MISSION.md"})
        self.check(ALLOWED, "Grep", {"pattern": "agent", "path": "lessons"})
        self.check(ALLOWED, "Glob", {"pattern": "lessons/*.html"})
        self.check(ALLOWED, "Bash", {"command": "ls lessons"})
        self.check(ALLOWED, "PowerShell", {"command": "Get-ChildItem lessons"})

    def test_input_it_cannot_read_is_blocked(self):
        for stdin in ("", "not json", "{}", '{"tool_name": "Read", "tool_input": {}}'):
            with self.subTest(stdin=stdin):
                self.assertEqual(run_guard(stdin).returncode, BLOCKED)


class HookRegistrationTest(unittest.TestCase):
    def test_settings_register_the_guard(self):
        settings = json.loads((TUTOR / ".claude" / "settings.json").read_text(encoding="utf-8"))
        entries = [
            (entry["matcher"], hook)
            for entry in settings["hooks"]["PreToolUse"]
            for hook in entry["hooks"]
            if SCRIPT.name in hook["command"]
        ]
        self.assertEqual(len(entries), 1)
        matcher, hook = entries[0]
        self.assertEqual(set(matcher.split("|")), {"Read", "Grep", "Glob", "Bash", "PowerShell"})
        self.assertEqual(hook["onFailure"], "block")


if __name__ == "__main__":
    unittest.main()
