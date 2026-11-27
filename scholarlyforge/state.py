\"\"\"Session state and versioning.\"\"\"

from __future__ import annotations

from datetime import datetime
from pathlib import Path


class SessionState:
    def __init__(self, run_dir: Path, initial_draft: str):
        self.run_dir = run_dir
        self.current_draft = initial_draft
        self.run_dir.mkdir(parents=True, exist_ok=True)
        (self.run_dir / "00_original.md").write_text(initial_draft, encoding="utf-8")

    @classmethod
    def create(cls, base_output: Path, draft: str) -> "SessionState":
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = base_output / f"run_{stamp}"
        return cls(run_dir, draft)

    def save_critique(self, cycle: int, text: str) -> None:
        path = self.run_dir / f"{cycle:02d}_critique.md"
        path.write_text(text, encoding="utf-8")

    def save_draft(self, cycle: int, text: str) -> None:
        path = self.run_dir / f"{cycle:02d}_draft.md"
        path.write_text(text, encoding="utf-8")
