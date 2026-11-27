\"\"\"CLI entry point for ScholarlyForge.\"\"\"

from __future__ import annotations

import argparse
from pathlib import Path

from .orchestrator import run_session


def main() -> None:
    parser = argparse.ArgumentParser(
        description="ScholarlyForge – long-horizon local academic text refinement"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    run_parser = sub.add_parser("run", help="Start an autonomous refinement session")
    run_parser.add_argument(
        "--input", "-i", type=Path, required=True, help="Path to the draft Markdown/text file"
    )
    run_parser.add_argument(
        "--config", "-c", type=Path, default=Path("config.yaml"), help="Config file"
    )
    run_parser.add_argument(
        "--hours", type=float, default=None, help="Override max hours from config"
    )
    run_parser.add_argument(
        "--output-dir", type=Path, default=None, help="Override output directory"
    )

    args = parser.parse_args()

    if args.command == "run":
        run_session(
            input_path=args.input,
            config_path=args.config,
            max_hours=args.hours,
            output_dir=args.output_dir,
        )


if __name__ == "__main__":
    main()
