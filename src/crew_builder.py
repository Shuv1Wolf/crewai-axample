from __future__ import annotations

from pathlib import Path

import yaml
from crewai import Agent, Crew, LLM, Process, Task

from config import Settings
from models import UserTask
from tools.duckduckgo_tool import duckduckgo_search


def _read_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def build_crew(payload: UserTask, settings: Settings) -> Crew:
    base_dir = Path(__file__).resolve().parent
    agents_cfg = _read_yaml(base_dir / "agents" / "agents.yaml")
    tasks_cfg = _read_yaml(base_dir / "agents" / "tasks.yaml")

    worker_llm = LLM(
        model=settings.gemini_model,
        api_key=settings.gemini_api_key,
        temperature=0.4,
    )

    manager_llm = LLM(
        model=settings.gemini_model,
        api_key=settings.gemini_api_key,
        temperature=0.2,
    )

    researcher = Agent(
        role=agents_cfg["researcher"]["role"],
        goal=agents_cfg["researcher"]["goal"],
        backstory=agents_cfg["researcher"]["backstory"],
        llm=worker_llm,
        tools=[duckduckgo_search],
        verbose=True,
        allow_delegation=False,
        max_iter=5,
    )

    writer = Agent(
        role=agents_cfg["writer"]["role"],
        goal=agents_cfg["writer"]["goal"],
        backstory=agents_cfg["writer"]["backstory"],
        llm=worker_llm,
        verbose=True,
        allow_delegation=False,
    )

    editor = Agent(
        role=agents_cfg["editor"]["role"],
        goal=agents_cfg["editor"]["goal"],
        backstory=agents_cfg["editor"]["backstory"],
        llm=worker_llm,
        verbose=True,
        allow_delegation=False,
    )

    publisher = Agent(
        role=agents_cfg["publisher"]["role"],
        goal=agents_cfg["publisher"]["goal"],
        backstory=agents_cfg["publisher"]["backstory"],
        llm=worker_llm,
        verbose=True,
        allow_delegation=False,
    )

    research_task = Task(
        description=tasks_cfg["research_task"]["description"].format(task=payload.task),
        expected_output=tasks_cfg["research_task"]["expected_output"],
        agent=researcher,
    )

    writing_task = Task(
        description=tasks_cfg["writing_task"]["description"].format(task=payload.task),
        expected_output=tasks_cfg["writing_task"]["expected_output"],
        agent=writer,
        context=[research_task],
    )

    editing_task = Task(
        description=tasks_cfg["editing_task"]["description"],
        expected_output=tasks_cfg["editing_task"]["expected_output"],
        agent=editor,
        context=[research_task, writing_task],
    )

    publish_task = Task(
        description=tasks_cfg["publish_task"]["description"],
        expected_output=tasks_cfg["publish_task"]["expected_output"],
        agent=publisher,
        context=[editing_task],
    )

    return Crew(
        agents=[researcher, writer, editor, publisher],
        tasks=[research_task, writing_task, editing_task, publish_task],
        process=Process.hierarchical,
        manager_llm=manager_llm,
        verbose=True,
    )