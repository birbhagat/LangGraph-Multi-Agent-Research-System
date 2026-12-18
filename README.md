# LangGraph Multi-Agent Research System

An AI-powered multi-agent research system built using **LangGraph, LangChain, and LLMs** to automate research workflows, coordinate specialized agents, and generate structured research reports.

##  Project Overview

This project demonstrates the development of an agentic AI system in which multiple specialized agents collaborate to perform research-related tasks.

Using LangGraph, the system organizes workflows into interconnected nodes, manages shared state, and controls execution through graph-based orchestration.

The project includes analyst creation, question answering, and research agent workflows.

##  Key Features

- **Multi-Agent Architecture:** Organizes research tasks into specialized AI workflows.
- **Analyst Generation:** Creates research analysts based on a given research topic.
- **Human-in-the-Loop:** Supports human feedback within the analyst creation workflow.
- **Question Answering:** Provides a dedicated workflow for answering questions.
- **Research Automation:** Implements a research agent workflow.
- **Graph-Based Orchestration:** Uses LangGraph for state management and workflow execution.
- **LLM Integration:** Integrates language models and external research tools.

##  Project Architecture

The project contains three registered LangGraph workflows:

1. `create_analysts` – Creates research analysts and supports human feedback.
2. `question_answer_graph` – Handles question-answering tasks.
3. `research_agent` – Implements the research workflow.

##  Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Agent orchestration and workflow management |
| LangChain | LLM application framework |
| OpenAI | Language model integration |
| Tavily | Web search integration |
| UV | Python dependency management |
| LangGraph Studio | Workflow visualization and debugging |

##  Project Structure

```text
LangGraph-Multi-Agent-Research-System/
│
├── src/
│   ├── utils/
│   │   ├── edges.py
│   │   ├── models.py
│   │   ├── nodes.py
│   │   ├── objects.py
│   │   ├── prompts.py
│   │   ├── states.py
│   │   └── tools.py
│   │
│   ├── agent.py
│   ├── answering_question.py
│   ├── creating_analysts.py
│   └── deep_agent.py
│
├── langgraph.json
├── main.py
├── pyproject.toml
├── uv.lock
├── .python-version
└── README.md
```

##  Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/birbhagat/LangGraph-Multi-Agent-Research-System.git

cd LangGraph-Multi-Agent-Research-System
```

### 2. Install dependencies

Install UV:

```bash
pip install uv
```

Install project dependencies:

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the root directory.

Add the API credentials required by your configured models and tools.

```env
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Do not share or commit your API keys.

### 4. Run the LangGraph development server

```bash
uv run langgraph dev
```

Open the LangGraph Studio URL displayed in the terminal.

##  Demo

Screenshots and workflow demonstrations will be added here.

##  Future Improvements

- Improve multi-agent collaboration.
- Add research evaluation and validation.
- Implement more robust error handling.
- Add detailed workflow visualizations.
- Improve report generation and source management.
