#!/usr/bin/env python3
"""
UAIOS unified event logger

Purpose:
    하나의 명령으로 다음 작업을 처리합니다.

    1. daily_timeline.md에 이벤트 기록
    2. Git 변경 파일 정보 기록
    3. last_verified_changes.md 업데이트
    4. update_session_bridge.py 실행

Usage:
    python TOOLS/log_event.py --source chatgpt --message "Workflow rule updated"
    python TOOLS/log_event.py --source claude --message "Claude finished session bridge update"
    python TOOLS/log_event.py --source user --message "Session end"

Notes:
    - Git 저장소 안에서 실행되어야 합니다.
    - UAIOS 루트 또는 하위 폴더 어디서 실행해도 루트를 자동 탐지합니다.
"""

import argparse
import subprocess
from datetime import datetime
from pathlib import Path
import sys


class UAIOSLogEvent:
    """UAIOS 작업 이벤트 기록 클래스"""

    def __init__(self):
        self.uaios_root = self.find_uaios_root()
        self.logs_dir = self.uaios_root / "LOGS"
        self.tools_dir = self.uaios_root / "TOOLS"

        self.timeline_file = self.logs_dir / "daily_timeline.md"
        self.verified_file = self.logs_dir / "last_verified_changes.md"
        self.update_script = self.tools_dir / "update_session_bridge.py"

        self.logs_dir.mkdir(parents=True, exist_ok=True)

    def find_uaios_root(self) -> Path:
        """UAIOS 루트를 자동 탐지"""
        current = Path.cwd()

        while current != current.parent:
            if (current / "AI_OS").exists() and (current / "TOOLS").exists():
                return current
            current = current.parent

        raise FileNotFoundError("UAIOS root directory not found.")

    def now(self) -> str:
        """현재 시간 문자열 반환"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def run_git_command(self, args):
        """Git 명령 실행"""
        try:
            result = subprocess.run(
                ["git"] + args,
                cwd=self.uaios_root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
            return result.returncode, result.stdout.strip(), result.stderr.strip()
        except Exception as e:
            return 1, "", str(e)

    def get_modified_files(self):
        """Git status 기준 변경 파일 목록 추출"""
        code, out, err = self.run_git_command(["status", "--short"])

        if code != 0:
            return [], f"git status failed: {err}"

        files = []
        for line in out.splitlines():
            line = line.strip()
            if not line:
                continue

            # 형식 예시:
            # M  file.py
            # ?? new_file.py
            # AM file.py
            # R  old.py -> new.py
            parts = line.split(maxsplit=1)
            if len(parts) < 2:
                continue

            file_part = parts[1].strip()
            files.append(file_part)

        return files, ""

    def get_latest_commit_summary(self):
        """최근 커밋 한 줄 요약"""
        code, out, err = self.run_git_command(["log", "-1", "--pretty=format:%h | %s"])

        if code != 0 or not out:
            return "No commit information available."
        return out

    def append_timeline(self, source: str, message: str):
        """daily_timeline.md에 이벤트 추가"""
        timestamp = self.now()

        if not self.timeline_file.exists():
            self.timeline_file.write_text(
                "# Daily Timeline\n\n",
                encoding="utf-8",
            )

        entry = f"- {timestamp} | {source} | {message}\n"

        with open(self.timeline_file, "a", encoding="utf-8") as f:
            f.write(entry)

    def write_verified_changes(self, source: str, message: str, modified_files):
        """last_verified_changes.md 갱신"""
        timestamp = self.now()
        latest_commit = self.get_latest_commit_summary()

        lines = []
        lines.append("# Last Verified File Changes")
        lines.append("")
        lines.append(f"Date:")
        lines.append(f"- {timestamp}")
        lines.append("")
        lines.append("Executor:")
        lines.append(f"- {source}")
        lines.append("")
        lines.append("Reviewed By:")
        lines.append("- ChatGPT + User")
        lines.append("")
        lines.append("Event Message:")
        lines.append(f"- {message}")
        lines.append("")
        lines.append("Modified Files:")

        if modified_files:
            for file_path in modified_files:
                lines.append(f"- {file_path}")
        else:
            lines.append("- No modified files detected")

        lines.append("")
        lines.append("Verification Method:")
        lines.append("- git status checked")
        lines.append("- logical review pending or completed by workflow")
        lines.append("")
        lines.append("Recent Commit:")
        lines.append(f"- {latest_commit}")
        lines.append("")
        lines.append("Status:")
        lines.append("- Recorded")
        lines.append("")

        self.verified_file.write_text("\n".join(lines), encoding="utf-8")

    def run_update_session_bridge(self):
        """update_session_bridge.py 실행"""
        if not self.update_script.exists():
            return False, "update_session_bridge.py not found."

        try:
            result = subprocess.run(
                [sys.executable, str(self.update_script)],
                cwd=self.uaios_root,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                check=False,
            )

            if result.returncode == 0:
                return True, result.stdout.strip()
            return False, result.stderr.strip() or result.stdout.strip()

        except Exception as e:
            return False, str(e)

    def print_summary(self, source: str, message: str, modified_files, update_ok: bool, update_msg: str):
        """실행 결과 출력"""
        print("UAIOS log_event completed")
        print("")
        print(f"Source: {source}")
        print(f"Message: {message}")
        print(f"Timeline file: {self.timeline_file}")
        print(f"Verified file: {self.verified_file}")
        print("")

        print("Modified files:")
        if modified_files:
            for file_path in modified_files:
                print(f"- {file_path}")
        else:
            print("- No modified files detected")

        print("")
        print("Session bridge update:")
        print(f"- Success: {update_ok}")
        if update_msg:
            print(f"- Detail: {update_msg}")

    def execute(self, source: str, message: str):
        """전체 작업 실행"""
        self.append_timeline(source, message)

        modified_files, git_error = self.get_modified_files()
        if git_error:
            modified_files = [f"Git status unavailable: {git_error}"]

        self.write_verified_changes(source, message, modified_files)

        update_ok, update_msg = self.run_update_session_bridge()

        self.print_summary(source, message, modified_files, update_ok, update_msg)


def parse_args():
    """명령행 인자 파싱"""
    parser = argparse.ArgumentParser(description="UAIOS unified event logger")
    parser.add_argument(
        "--source",
        required=True,
        choices=["chatgpt", "claude", "user", "system"],
        help="Event source",
    )
    parser.add_argument(
        "--message",
        required=True,
        help="Event message",
    )
    return parser.parse_args()


def main():
    """메인 실행 함수"""
    args = parse_args()

    try:
        app = UAIOSLogEvent()
        app.execute(args.source, args.message)
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())