# src/main.py
from __future__ import annotations

import argparse
import re
from datetime import datetime
from pathlib import Path

from config import Settings
from crew_builder import build_crew
from logger import setup_logger
from models import UserTask


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run CrewAI multi-agent system from CLI",
    )
    parser.add_argument(
        "--task",
        type=str,
        help="Task for the agents",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="output",
        help="Directory for saved markdown files",
    )
    return parser.parse_args()


def prompt_task(value: str | None) -> str:
    if value and value.strip():
        return value.strip()
    return input("Введите задачу: ").strip()


def slugify(value: str, max_length: int = 60) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^\w\s-]", "", value, flags=re.UNICODE)
    value = re.sub(r"[-\s]+", "-", value, flags=re.UNICODE).strip("-_")
    return value[:max_length] or "result"


def save_markdown(task_text: str, content: str, output_dir: str) -> Path:
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{slugify(task_text)}.md"
    file_path = directory / filename

    file_path.write_text(content, encoding="utf-8")
    return file_path


def main() -> None:
    args = parse_args()

    settings = Settings.from_env()
    setup_logger(settings.log_level)

    task_text = prompt_task(args.task)
    request = UserTask(task=task_text)

    crew = build_crew(request, settings)
    result = crew.kickoff(inputs={"task": request.task})

    markdown_content = str(result)
    saved_path = save_markdown(
        task_text=request.task,
        content=markdown_content,
        output_dir=args.output_dir,
    )

    print("\n" + "=" * 80)
    print(markdown_content)
    print("=" * 80)
    print(f"Saved to: {saved_path}")


if __name__ == "__main__":
    main()