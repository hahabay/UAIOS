#!/usr/bin/env python3
"""
UAIOS timeline logger

Purpose:
    작업 중 중요한 이벤트를 시간순으로 기록합니다.
    ChatGPT 논의 결과, Claude 작업 시작/완료, 사용자 판단 등을
    LOGS/daily_timeline.md에 누적 기록합니다.

Usage examples:
    python TOOLS/timeline_logger.py --source chatgpt --message "Git-centered workflow adopted"
    python TOOLS/timeline_logger.py --source claude --message "Updated session bridge logic"
    python TOOLS/timeline_logger.py --source user --message "Approved git diff after review"
"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path


class TimelineLogger:
    def __init__(self, uaios_root: str | None = None) -> None:
        if uaios_root is None:
            uaios_root = self._find_uaios_root()
        self.uaios_root = Path(uaios_root)
        self.logs_dir = self.uaios_root / "LOGS"
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.timeline_file = self.logs_dir / "daily_timeline.md"

    def _find_uaios_root(self) -> str:
        current = Path.cwd()
        while current != current.parent:
            if (current / "AI_OS").exists() and (current / "TOOLS").exists():
                return str(current)
            current = current.parent
        if (Path.cwd() / "AI_OS").exists():
            return str(Path.cwd())
        raise FileNotFoundError("UAIOS 루트 디렉토리를 찾을 수 없습니다.")

    def _ensure_header(self) -> None:
        if self.timeline_file.exists():
            return
        self.timeline_file.write_text(
            "# Daily Timeline\n\n작업 중 중요한 이벤트를 시간순으로 기록합니다.\n\n",
            encoding="utf-8",
        )

    def append_event(self, source: str, message: str) -> None:
        self._ensure_header()
        now = datetime.now()
        day_header = f"## {now.strftime('%Y-%m-%d')}"
        timestamp = now.strftime("%H:%M:%S")
        entry = f"- {timestamp} [{source.upper()}] {message}\n"

        content = self.timeline_file.read_text(encoding="utf-8")
        if day_header not in content:
            if not content.endswith("\n"):
                content += "\n"
            content += f"\n{day_header}\n"
        content += entry
        self.timeline_file.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="UAIOS daily timeline logger")
    parser.add_argument("--source", required=True, choices=["chatgpt", "claude", "user", "system", "git"])
    parser.add_argument("--message", required=True)
    parser.add_argument("--uaios-root", default=None)
    args = parser.parse_args()

    logger = TimelineLogger(args.uaios_root)
    logger.append_event(args.source, args.message)
    print("✅ Timeline event recorded")
    print(f"   source: {args.source}")
    print(f"   message: {args.message}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
