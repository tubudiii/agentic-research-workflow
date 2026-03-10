# 🎓 University Research Agent

**An AI-powered research agent that analyzes universities and generates professional research reports automatically.**

---

## Project Overview

University Research Agent is an intelligent system that automates the process of researching universities related to any academic topic. Given a topic such as _"Top universities for Artificial Intelligence research"_, the agent autonomously generates search queries, gathers data from the web, summarizes findings using a large language model, and produces a structured **PDF research report**.

This project demonstrates how AI agents can streamline academic research by combining web search, LLM-powered analysis, and automated report generation into a single pipeline — eliminating hours of manual work.

---

## Features

- **AI-Powered Academic Research** — Automatically investigates universities related to any topic
- **Smart Query Generation** — LLM generates targeted search queries covering rankings, programs, labs, and faculty
- **Web Research via Tavily** — Retrieves real-time data from academic and institutional sources
- **LLM-Powered Summarization** — Extracts structured insights: university names, research areas, statistics, and sources
- **Structured Research Reports** — Generates reports with executive summary, rankings, programs, faculty, and recommendations
- **Automatic PDF Generation** — Converts the final report from Markdown → HTML → PDF using WeasyPrint
- **FastAPI REST Interface** — Simple API endpoint to submit research topics
- **Async Background Processing** — Celery + Redis handle long-running research tasks without blocking

---

## Agent Workflow

The system follows a **6-step agentic workflow**:

```
┌─────────────────────────────────┐
│  1. User Inputs Research Topic  │
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  2. Generate Search Queries     │
│     (LLM generates 5 queries)  │
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  3. Web Search (Tavily)         │
│     Search for each query       │
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  4. Summarize Results (LLM)     │
│     Extract academic insights   │
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  5. Generate Research Report    │
│     Structured university report│
└──────────────┬──────────────────┘
               ▼
┌─────────────────────────────────┐
│  6. Convert to PDF              │
│     Markdown → HTML → PDF       │
└─────────────────────────────────┘
```

---

## Example API Request

**Endpoint:**

```
POST /research
```

**Request body:**

```json
{
  "topic": "Top universities for Artificial Intelligence research"
}
```

**Response:**

```json
{
  "message": "Processing!"
}
```

The report is generated asynchronously in the background and saved as `report.pdf`.

---

## Example Generated Report

The agent produces a professional research document with the following structure:

```
University Research Report
Topic: Top Universities for Artificial Intelligence Research

├── Executive Summary
├── Top Universities for the Topic
├── Research Strengths by Institution
├── Academic Programs and Labs
├── Notable Faculty and Research Groups
├── Global Rankings and Reputation
├── Recommendations for Students or Researchers
└── References and Sources
```

---

## Example PDF Output

Below is a preview of what the generated report contains:

> ### University Research Report
>
> **Topic:** Top Universities for Artificial Intelligence Research
>
> ---
>
> #### Executive Summary
>
> Artificial Intelligence research has become one of the most competitive
> academic fields globally. Leading universities such as MIT, Stanford,
> and Carnegie Mellon dominate the field due to their strong research labs,
> faculty expertise, and industry collaboration. This report analyzes the
> top institutions, their programs, and provides recommendations for
> prospective students and researchers.
>
> #### Top Universities for AI Research
>
> 1. Massachusetts Institute of Technology (MIT)
> 2. Stanford University
> 3. Carnegie Mellon University
> 4. University of Oxford
> 5. National University of Singapore
>
> #### Recommendations
>
> | Priority | Recommendation                                | Target Audience |
> | -------- | --------------------------------------------- | --------------- |
> | High     | Apply to MIT CSAIL for AI PhD programs        | PhD candidates  |
> | High     | Explore Stanford HAI for interdisciplinary AI | Researchers     |
> | Medium   | Consider CMU Robotics Institute               | MS students     |

---

## Tech Stack

| Technology         | Purpose                                                          |
| ------------------ | ---------------------------------------------------------------- |
| **FastAPI**        | REST API server                                                  |
| **Celery**         | Async background task processing                                 |
| **Redis**          | Message broker for Celery                                        |
| **Tavily Search**  | Web search API for research data                                 |
| **OpenRouter LLM** | AI model for query generation, summarization, and report writing |
| **Markdown**       | Report formatting                                                |
| **WeasyPrint**     | HTML to PDF conversion                                           |

---

## Project Structure

```
app/
├── main.py                  # FastAPI application and endpoints
├── celery_app.py            # Celery configuration
├── modules/
│   └── research/
│       ├── tasks.py         # Celery task and research pipeline
│       ├── methods.py       # Query generation, web search, report generation
│       ├── prompt.py        # LLM system prompt for report generation
│       └── schema.py        # Pydantic schemas for request/response
└── utils/
    ├── openai.py            # OpenRouter LLM client
    └── tavily.py            # Tavily search client
```

---

## Setup Instructions

### 1. Prerequisites (macOS)

```bash
brew install redis glib pango gdk-pixbuf cairo libffi
```

### 2. Clone the repository

```bash
git clone <repository-url>
cd university-research-agent
```

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 5. Start Redis

```bash
make redis-start
```

### 6. Run FastAPI server

```bash
make dev
```

### 7. Start Celery worker

In a separate terminal:

```bash
make celery
```

---

## Environment Variables

| Variable             | Description                       |
| -------------------- | --------------------------------- |
| `OPENROUTER_API_KEY` | API key for OpenRouter LLM access |
| `TAVILY_API_KEY`     | API key for Tavily web search     |

---

## Running the Project

**Start the API server:**

```bash
uv run uvicorn app.main:app --reload
```

**Start the Celery worker:**

```bash
uv run celery -A app.celery_app worker --loglevel=info
```

**Or use the Makefile shortcuts:**

```bash
make dev       # Start FastAPI dev server
make celery    # Start Celery worker
make redis-start  # Start Redis
```

---

## Example Output

The system generates a PDF research report automatically and saves it to:

```
report.pdf
```

The report contains a full academic analysis of universities related to the submitted topic, including rankings, research strengths, programs, faculty, and actionable recommendations.

---

## Future Improvements

- 📊 Multi-source academic data (Google Scholar, Scopus, university APIs)
- 📋 University comparison tables with side-by-side metrics
- 📈 Ranking visualizations and trend charts
- 🔍 Research trend analysis over time
- 📁 Configurable output path and report naming
- 🌐 Support for region-specific university analysis

---

## License

MIT License
