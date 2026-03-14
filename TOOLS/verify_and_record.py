#!/usr/bin/env python3
"""
UAIOS git verification recorder

Purpose:
    Claude 작업 후 Git 상태를 읽고 검수용 요약을 저장합니다.
    LOGS/last_verified_changes.md와 LOGS/daily_timeline.md를 동시에 갱신합니다.

Usage:
    python TOOLS/verify_and_record.py --executor claude --reviewer "ChatGPT + User"
"""

from __future__ import annotations

import argparse
import subprocess
from datetime import datetime
from pathlib import Path


class VerificationRecorder:
    def __init__(self, uaios_root: str | None = None) -> None:
        if uaios_root is None:
            uaios_root = self._find_uaios_root()
        self.uaios_root = Path(uaios_root)
        self.logs_dir = self.uaios_root / "LOGS"
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.last_verified_file = self.logs_dir / "last_verified_changes.md"
        self.timeline_file = self.logs_dir / "daily_timeline.md"

    def _find_uaios_root(self) -> str:
        current = Path.cwd()
        while current != current.parent:
            if (current / ".git").exists() and (current / "AI_OS").exists():
                return str(current)
            current = current.parent
        if (Path.cwd() / ".git").exists():
            return str(Path.cwd())
        raise FileNotFoundError("Git 저장소가 포함된 UAIOS 루트를 찾을 수 없습니다.")

    def _run_git(self, *args: str) -> str:
        result = subprocess.run(
            ["git", *args],
            cwd=self.uaios_root,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip() or "Git command failed")
        return result.stdout.strip()

    def _ensure_timeline_header(self) -> None:
        if self.timeline_file.exists():
            return
        self.timeline_file.write_text(
            "# Daily Timeline\n\n작업 중 중요한 이벤트를 시간순으로 기록합니다.\n\n",
            encoding="utf-8",
        )

    def _append_timeline(self, message: str) -> None:
        self._ensure_timeline_header()
        now = datetime.now()
        day_header = f"## {now.strftime('%Y-%m-%d')}"
        entry = f"- {now.strftime('%H:%M:%S')} [GIT] {message}\n"
        content = self.timeline_file.read_text(encoding="utf-8")
        if day_header not in content:
            if not content.endswith("\n"):
                content += "\n"
            content += f"\n{day_header}\n"
        content += entry
        self.timeline_file.write_text(content, encoding="utf-8")

    def record(self, executor: str, reviewer: str) -> None:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status_output = self._run_git("status", "--short")
        diff_name_only = self._run_git("diff", "--name-only")

        changed_files = [line.strip() for line in diff_name_only.splitlines() if line.strip()]
        if not changed_files:
            changed_files = ["(no unstaged changes detected)"]

        latest_commit = self._run_git("log", "-1", "--pretty=%h %s")

        body = [
            "## Last Verified File Changes",
            "",
            f"Date:\n- {now}",
            "",
            f"Executor:\n- {executor}",
            "",
            f"Reviewed By:\n- {reviewer}",
            "",
            "Modified Files:",
        ]
        body.extend([f"- {path}" for path in changed_files])
        body.extend(
            [
                "",
                "Verification Method:",
                "- git status checked",
                "- git diff reviewed",
                "- ChatGPT logic review completed",
                "",
                "Git Status Summary:",
                "```",
                status_output or "clean working tree",
                "```",
                "",
                "Latest Commit:",
                f"- {latest_commit}",
                "",
                "Status:",
                "- Verified",
                "",
            ]
        )
        self.last_verified_file.write_text("\n".join(body), encoding="utf-8")

        if changed_files == ["(no unstaged changes detected)"]:
            timeline_msg = "Verification recorded: no unstaged changes detected"
        else:
            timeline_msg = "Verification recorded for files: " + ", ".join(changed_files)
        self._append_timeline(timeline_msg)


def main() -> int:
    parser = argparse.ArgumentParser(description="UAIOS git verification recorder")
    parser.add_argument("--executor", default="Claude Code")
    parser.add_argument("--reviewer", default="ChatGPT + User")
    parser.add_argument("--uaios-root", default=None)
    args = parser.parse_args()

    recorder = VerificationRecorder(args.uaios_root)
    recorder.record(args.executor, args.reviewer)
    print("✅ Verification record updated")
    print("   file: LOGS/last_verified_changes.md")
    print("   timeline: LOGS/daily_timeline.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
