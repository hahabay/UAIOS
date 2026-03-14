#!/usr/bin/env python3
"""
UAIOS Session Bridge Auto-Update Script

Purpose:
    자동으로 uaios_session_bridge.md를 업데이트합니다.
    세션 종료 시 실행하면 TASK 상태, 타임라인, 최근 검수 파일 정보를 반영합니다.

Usage:
    python3 TOOLS/update_session_bridge.py

Notes:
    - TASKS 상태를 갱신합니다.
    - LOGS/daily_timeline.md 내용을 브리지에 반영합니다.
    - LOGS/last_verified_changes.md 내용을 브리지에 반영합니다.
"""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path


class SessionBridgeUpdater:
    """UAIOS 세션 브리지 파일 자동 업데이트 클래스"""

    def __init__(self, uaios_root: str | None = None) -> None:
        if uaios_root is None:
            uaios_root = self._find_uaios_root()

        self.uaios_root = Path(uaios_root)
        self.bridge_file = self.uaios_root / "AI_OS" / "uaios_session_bridge.md"
        self.tasks_dir = self.uaios_root / "TASKS"
        self.projects_dir = self.uaios_root / "PROJECTS"
        self.tools_dir = self.uaios_root / "TOOLS"
        self.templates_dir = self.uaios_root / "TEMPLATES"
        self.skills_dir = self.uaios_root / "SKILLS"
        self.logs_dir = self.uaios_root / "LOGS"
        self.ai_os_dir = self.uaios_root / "AI_OS"
        self.timeline_file = self.logs_dir / "daily_timeline.md"
        self.last_verified_file = self.logs_dir / "last_verified_changes.md"

        self.timestamp = datetime.now().isoformat()

    def _find_uaios_root(self) -> str:
        current = Path.cwd()
        while current != current.parent:
            if (current / "AI_OS").exists() and (current / "PROJECTS").exists():
                return str(current)
            current = current.parent
        if (Path.cwd() / "AI_OS").exists():
            return str(Path.cwd())
        raise FileNotFoundError("UAIOS 루트 디렉토리를 찾을 수 없습니다.")

    def read_file_content(self, file_path: Path) -> str | None:
        try:
            return file_path.read_text(encoding="utf-8")
        except Exception:
            return None

    def read_tasks_state(self) -> dict[str, list[str]]:
        return {
            "completed": self._read_task_file("completed.md"),
            "in_progress": self._read_task_file("in_progress.md"),
            "backlog": self._read_task_file("backlog.md"),
        }

    def _read_task_file(self, filename: str) -> list[str]:
        file_path = self.tasks_dir / filename
        if not file_path.exists():
            return []

        content = self.read_file_content(file_path)
        if not content:
            return []

        tasks: list[str] = []
        for raw in content.splitlines():
            line = raw.strip()
            if line.startswith("- ") or line.startswith("* "):
                task = line[2:].strip()
                if task:
                    tasks.append(task)
        return tasks

    def get_system_summary(self) -> dict[str, int]:
        return {
            "projects": self._count_items(self.projects_dir),
            "skills": self._count_items(self.skills_dir),
            "tools": self._count_markdown_files(self.tools_dir),
            "ai_os_files": self._count_markdown_files(self.ai_os_dir),
        }

    def _count_items(self, directory: Path) -> int:
        if not directory.exists():
            return 0
        return len([d for d in directory.iterdir() if d.is_dir()])

    def _count_markdown_files(self, directory: Path) -> int:
        if not directory.exists():
            return 0
        return len(list(directory.rglob("*.md")))

    def build_tasks_section(self, tasks_state: dict[str, list[str]], summary: dict[str, int]) -> str:
        completed_count = len(tasks_state["completed"])
        in_progress_count = len(tasks_state["in_progress"])
        backlog_count = len(tasks_state["backlog"])

        section = f"""## 6. 현재 TASK 상태 요약

### 작업 현황
| 상태 | 개수 |
|------|------|
| 완료됨 (Completed) | {completed_count} |
| 진행 중 (In Progress) | {in_progress_count} |
| 백로그 (Backlog) | {backlog_count} |

### 시스템 통계
- Projects: {summary['projects']}개
- Skills: {summary['skills']}개
- Tools: {summary['tools']}개
- AI_OS Files: {summary['ai_os_files']}개

"""

        if tasks_state["completed"]:
            section += "### ✅ 최근 완료 작업\n"
            for task in tasks_state["completed"][-5:]:
                section += f"- {task}\n"
            section += "\n"

        if tasks_state["in_progress"]:
            section += "### 🔄 현재 진행 중\n"
            for task in tasks_state["in_progress"]:
                section += f"- {task}\n"
            section += "\n"

        return section.rstrip()

    def build_timeline_section(self) -> str:
        title = "## Today Timeline"
        if not self.timeline_file.exists():
            return (
                f"{title}\n\n"
                "- 아직 기록된 타임라인이 없습니다.\n"
                "- 작업 중 중요한 결정이 나오면 timeline_logger.py로 즉시 기록하세요."
            )

        content = self.timeline_file.read_text(encoding="utf-8").strip()
        lines = [line for line in content.splitlines() if line.strip()]

        day_headers = [i for i, line in enumerate(lines) if line.startswith("## ")]
        if not day_headers:
            body_lines = lines[-10:]
        else:
            start_idx = day_headers[-1]
            body_lines = lines[start_idx:]

        return title + "\n\n" + "\n".join(body_lines)

    def build_last_verified_section(self) -> str:
        title = "## Last Verified File Changes"
        if not self.last_verified_file.exists():
            return (
                f"{title}\n\n"
                "- 아직 기록된 검수 결과가 없습니다.\n"
                "- Claude 작업 후 verify_and_record.py를 실행해 검수 결과를 저장하세요."
            )

        content = self.last_verified_file.read_text(encoding="utf-8").strip()
        if content.startswith(title):
            return content
        return title + "\n\n" + content

    def _upsert_section(self, content: str, section_title: str, new_section: str) -> str:
        pattern = rf"{re.escape(section_title)}.*?(?=\n## [^#]|$)"
        if re.search(pattern, content, flags=re.DOTALL):
            return re.sub(pattern, new_section.rstrip(), content, flags=re.DOTALL)
        if not content.endswith("\n"):
            content += "\n"
        return content.rstrip() + "\n\n" + new_section.rstrip() + "\n"

    def _dedupe_last_verified_section(self, content: str) -> str:
        title = "## Last Verified File Changes"
        matches = list(re.finditer(rf"{re.escape(title)}.*?(?=\n## [^#]|$)", content, flags=re.DOTALL))
        if len(matches) <= 1:
            return content
        last_block = matches[-1].group(0).rstrip()
        content = re.sub(rf"{re.escape(title)}.*?(?=\n## [^#]|$)", "", content, flags=re.DOTALL)
        content = content.rstrip() + "\n\n" + last_block + "\n"
        return content

    def update_bridge_file(self) -> bool:
        if not self.bridge_file.exists():
            print(f"❌ 브리지 파일을 찾을 수 없습니다: {self.bridge_file}")
            return False

        try:
            content = self.read_file_content(self.bridge_file)
            if content is None:
                print("❌ 브리지 파일 내용을 읽을 수 없습니다.")
                return False

            tasks_state = self.read_tasks_state()
            summary = self.get_system_summary()

            tasks_section = self.build_tasks_section(tasks_state, summary)
            timeline_section = self.build_timeline_section()
            verified_section = self.build_last_verified_section()

            content_updated = self._upsert_section(content, "## 6. 현재 TASK 상태 요약", tasks_section)
            content_updated = self._upsert_section(content_updated, "## Today Timeline", timeline_section)
            content_updated = self._upsert_section(content_updated, "## Last Verified File Changes", verified_section)
            content_updated = self._dedupe_last_verified_section(content_updated)

            content_updated = re.sub(
                r"\*\*마지막 업데이트\*\*: [\d\-T:.]+",
                f"**마지막 업데이트**: {self.timestamp}",
                content_updated,
            )

            self.bridge_file.write_text(content_updated, encoding="utf-8")

            print("✅ 브리지 파일 업데이트 완료")
            print(f"   파일: {self.bridge_file}")
            print(f"   시간: {self.timestamp}")
            print("\n📊 시스템 상태:")
            print(f"   - 완료: {len(tasks_state['completed'])}")
            print(f"   - 진행 중: {len(tasks_state['in_progress'])}")
            print(f"   - 백로그: {len(tasks_state['backlog'])}")
            print(f"   - 프로젝트: {summary['projects']}개")
            return True
        except Exception as e:
            print(f"❌ 업데이트 중 오류: {e}")
            return False


def main() -> int:
    print("🔄 UAIOS 세션 브리지 업데이트 시작...\n")
    try:
        updater = SessionBridgeUpdater()
        print(f"✓ UAIOS 루트: {updater.uaios_root}\n")
        success = updater.update_bridge_file()
        print("\n✅ 업데이트 완료!" if success else "\n❌ 업데이트 실패")
        return 0 if success else 1
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
