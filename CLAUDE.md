# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **Dynamic Research Agent** - an autonomous, tool-using, self-reflective AI research agent built with LangGraph. It handles knowledge-based tasks by planning, executing steps with tools, reflecting on results, and adjusting dynamically.

## Architecture

**Core Pattern:** Cyclic LangGraph state machine with these nodes:
- **PLANNER** → Generates step-by-step plans using LLM
- **EXECUTOR** → Executes steps by invoking tools
- **REFLECTOR** → Evaluates output quality, decides if replanning needed
- **ROUTER** → Routes to next node based on conditions

**Key Components:**
- `src/research_agent/core/` - State machine, planner, executor, reflector, router
- `src/research_agent/tools/` - Tool registry + web search, PDF reader, file manager, code executor, vector search
- `src/research_agent/rag/` - FAISS-based RAG with sentence-transformers embeddings
- `src/research_agent/memory/` - Short-term (conversation buffer) + long-term (vector store) memory
- `src/research_agent/api/` - FastAPI web server
- `src/research_agent/output/` - Markdown formatter, PDF export

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Agent Framework | LangGraph, LangChain |
| LLM Provider | Ollama (local, default: Llama 3) |
| Vector Store | FAISS |
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 |
| Web API | FastAPI, uvicorn |
| PDF Processing | PyMuPDF |
| Code Execution | RestrictedPython |

## Key Commands

```bash
# Install dependencies (when pyproject.toml exists)
uv sync

# Start Ollama (separate terminal)
ollama serve
ollama pull llama3

# Ingest documents into RAG
python scripts/ingest_documents.py --dir data/documents/

# Run CLI agent
python scripts/run_agent.py "your research query"

# Start API server
uvicorn src.research_agent.api.app:app --reload
```

## Configuration

Environment variables (see `.env.example`):
- `LLM_PROVIDER`, `LLM_MODEL`, `LLM_BASE_URL` - Ollama settings
- `TAVILY_API_KEY` - Web search API
- `MAX_ITERATIONS` - Guard against infinite loops (default: 10)

## Current State

**Phase 1 (Foundation) in progress.** Project scaffolding exists; core components need implementation.
