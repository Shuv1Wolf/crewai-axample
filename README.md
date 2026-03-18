# CrewAI Multi-Agent System (Gemini + DuckDuckGo)

## Overview

This project implements a production-oriented multi-agent system using **CrewAI** with **Google Gemini** as the language model and **DuckDuckGo** as a free internet search tool.

The system is designed to process arbitrary user tasks from the command line, orchestrate multiple agents, and produce a structured final result saved as a Markdown file.

---

## Architecture

The system consists of the following agents:

- **Researcher**
  - Performs task analysis
  - Uses DuckDuckGo to retrieve relevant information from the internet

- **Writer**
  - Produces a structured draft based on research

- **Editor**
  - Improves clarity, consistency, and readability

- **Publisher**
  - Converts the final output into clean Markdown

- **Manager**
  - Coordinates the workflow using a hierarchical process

---

## Project Structure

```text
crewai_multiagent_gemini/
├─ src/
│  ├─ main.py
│  ├─ config.py
│  ├─ logger.py
│  ├─ crew_builder.py
│  ├─ models.py
│  ├─ agents/
│  │  ├─ agents.yaml
│  │  └─ tasks.yaml
│  └─ tools/
│     └─ duckduckgo_tool.py
├─ .env
├─ requirements.txt
├─ pyproject.toml
└─ README.md
```

---

## Requirements

- Python 3.11+
- Gemini API key

---

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini/gemini-1.5-flash
LOG_LEVEL=INFO
```

---

## Usage

Run the system via CLI:

```bash
python src/main.py --task "Compare CrewAI and LangGraph with pros and cons"
```

If no task is provided, the system will prompt for input interactively:

```bash
python src/main.py
```

---

## Output

- The final result is printed to the console
- A Markdown file is automatically saved in the `output/` directory

Example:

```text
output/20260318_153000_compare-crewai-langgraph.md
```

---

## Internet Access

The system uses a custom **DuckDuckGo search tool**:

- No API key required
- Fully free
- Integrated as a CrewAI tool
- Available only to the Researcher agent

---

## Design Principles

- Clear separation of concerns
- Configuration-driven agents and tasks (YAML)
- Typed input models (Pydantic)
- Extensible tool system
- Deterministic workflow (hierarchical orchestration)

---

## Limitations

- DuckDuckGo results may be inconsistent or rate-limited
- The system does not perform full web scraping (only search results)
- Gemini may produce less structured outputs compared to stricter models

---