\"\"\"Main long-running orchestration loop.\"\"\"

from __future__ import annotations

import time
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

import yaml
from rich.console import Console
from rich.panel import Panel

from .models import OllamaClient
from .prompts import CRITIC_SYSTEM, STYLE_SYSTEM, VOICE_SYSTEM
from .state import SessionState

console = Console()


def load_config(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def run_session(
    input_path: Path,
    config_path: Path,
    max_hours: float | None = None,
    output_dir: Path | None = None,
) -> None:
    if not config_path.exists():
        console.print(f"[red]Config not found: {config_path}[/red]")
        console.print("Copy config.example.yaml → config.yaml and edit it.")
        return

    config = load_config(config_path)
    session_cfg = config.get("session", {})
    hours = max_hours if max_hours is not None else session_cfg.get("max_hours", 6)
    out_dir = output_dir or Path(config.get("output", {}).get("directory", "./runs"))

    draft = input_path.read_text(encoding="utf-8")
    state = SessionState.create(out_dir, draft)

    client = OllamaClient(
        base_url=config.get("ollama_base_url", "http://localhost:11434"),
        models=config.get("models", {}),
    )

    end_time = datetime.now() + timedelta(hours=hours)
    cycle = 0
    min_interval = session_cfg.get("min_cycle_interval_minutes", 25) * 60
    sleep_secs = session_cfg.get("sleep_between_cycles_seconds", 30)

    console.print(
        Panel.fit(
            f"[bold]ScholarlyForge[/bold] starting\n"
            f"Input: {input_path}\n"
            f"Max duration: {hours} h\n"
            f"Output: {state.run_dir}",
            title="Session started",
        )
    )

    while datetime.now() < end_time:
        cycle += 1
        cycle_start = time.time()
        console.rule(f"Cycle {cycle}")

        # --- 1. Critic pass ---
        console.print("[cyan]→ Structural & argumentative critique...[/cyan]")
        critique = client.chat(
            role="critic",
            system=CRITIC_SYSTEM,
            user=(
                f"Current draft:\n\n{state.current_draft}\n\n"
                f"Objectives:\n" + "\n".join(f"- {o}" for o in config.get("objectives", []))
            ),
        )
        state.save_critique(cycle, critique)

        # --- 2. Style edit ---
        console.print("[cyan]→ Academic style revision...[/cyan]")
        revised = client.chat(
            role="style_editor",
            system=STYLE_SYSTEM,
            user=(
                f"Draft:\n\n{state.current_draft}\n\n"
                f"Critique and revision plan:\n\n{critique}\n\n"
                "Produce the full revised text. Preserve meaning and authorial intent."
            ),
        )

        # --- 3. Voice refine ---
        console.print("[cyan]→ Human voice & clarity pass...[/cyan]")
        polished = client.chat(
            role="voice_refiner",
            system=VOICE_SYSTEM,
            user=(
                f"Text after style revision:\n\n{revised}\n\n"
                "Improve natural cadence and remove any residual AI-typical phrasing "
                "while keeping the academic register. Return the full polished text."
            ),
        )

        state.save_draft(cycle, polished)
        state.current_draft = polished

        elapsed = time.time() - cycle_start
        console.print(f"[green]Cycle {cycle} finished in {elapsed/60:.1f} min[/green]")

        # Respect minimum interval and remaining time
        remaining = (end_time - datetime.now()).total_seconds()
        if remaining < 60:
            break

        sleep_time = max(sleep_secs, min_interval - elapsed)
        if sleep_time > 0 and remaining > sleep_time + 30:
            console.print(f"Sleeping {sleep_time/60:.1f} min before next cycle...")
            time.sleep(sleep_time)

    # Final output
    final_path = state.run_dir / "final.md"
    final_path.write_text(state.current_draft, encoding="utf-8")
    console.print(
        Panel.fit(
            f"[bold green]Session complete[/bold green]\n"
            f"Cycles completed: {cycle}\n"
            f"Final draft: {final_path}\n"
            f"All artifacts: {state.run_dir}",
            title="Done",
        )
    )
