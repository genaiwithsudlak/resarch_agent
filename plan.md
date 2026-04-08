# 🧠 Dynamic Research Agent — Implementation Plan

> **Goal:** Build a general-purpose, autonomous, tool-using, self-reflective AI research agent capable of handling any knowledge-based task dynamically.

---

## 📁 Project Structure

```
resarch_agent/
├── pyproject.toml
├── requirements.txt
├── plan.md
├── README.md
├── .env.example
├── .gitignore
│
├── src/
│   └── research_agent/
│       ├── __init__.py
│       │
│       ├── core/                    # Core agent logic
│       │   ├── __init__.py
│       │   ├── graph.py             # LangGraph state machine (main orchestrator)
│       │   ├── state.py             # Agent state schema (TypedDict)
│       │   ├── planner.py           # Dynamic task planner (LLM-driven)
│       │   ├── executor.py          # Step executor (calls tools)
│       │   ├── reflector.py         # Self-evaluation / reflection node
│       │   └── router.py            # Conditional routing logic
│       │
│       ├── tools/                   # All agent tools
│       │   ├── __init__.py
│       │   ├── registry.py          # Tool registry (auto-discovery)
│       │   ├── web_search.py        # Tavily / SerpAPI web search
│       │   ├── pdf_reader.py        # PDF ingestion + text extraction
│       │   ├── file_manager.py      # Read/write notes, reports to disk
│       │   ├── code_executor.py     # Sandboxed Python code execution
│       │   └── vector_search.py     # FAISS similarity search tool
│       │
│       ├── memory/                  # Memory subsystem
│       │   ├── __init__.py
│       │   ├── short_term.py        # Conversation buffer (current session)
│       │   ├── long_term.py         # Persistent vector store memory
│       │   └── store.py             # Unified memory interface
│       │
│       ├── rag/                     # Retrieval-Augmented Generation
│       │   ├── __init__.py
│       │   ├── embeddings.py        # Embedding model wrapper
│       │   ├── indexer.py           # Document chunking + FAISS indexing
│       │   └── retriever.py         # Semantic retrieval from FAISS
│       │
│       ├── output/                  # Output formatting
│       │   ├── __init__.py
│       │   ├── formatter.py         # Markdown / bullet-point formatter
│       │   └── exporter.py          # Export to PDF / Markdown files
│       │
│       ├── config/                  # Configuration
│       │   ├── __init__.py
│       │   ├── settings.py          # Pydantic settings (env vars)
│       │   └── logging.py           # Structured logging setup
│       │
│       └── api/                     # FastAPI web server
│           ├── __init__.py
│           ├── app.py               # FastAPI app factory
│           ├── routes.py            # API endpoints
│           └── schemas.py           # Request/Response Pydantic models
│
├── data/                            # Runtime data (gitignored)
│   ├── faiss_index/                 # FAISS vector indices
│   ├── documents/                   # Uploaded PDFs / books
│   ├── notes/                       # Agent-generated notes
│   └── reports/                     # Agent-generated reports
│
├── tests/
│   ├── __init__.py
│   ├── test_planner.py
│   ├── test_tools.py
│   ├── test_rag.py
│   ├── test_memory.py
│   └── test_api.py
│
└── scripts/
    ├── ingest_documents.py          # Batch-ingest PDFs into FAISS
    └── run_agent.py                 # CLI entry point
```

---

## 🏗️ Architecture Deep-Dive

### State Machine (LangGraph)

The agent is a **cyclic state graph** with the following nodes:

```
                    ┌──────────────┐
                    │  User Input  │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │   PLANNER    │  ← LLM generates step-by-step plan
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
              ┌────►│   EXECUTOR   │  ← Executes current step (calls tools)
              │     └──────┬───────┘
              │            │
              │     ┌──────▼───────┐
              │     │  REFLECTOR   │  ← Evaluates quality, decides next action
              │     └──────┬───────┘
              │            │
              │     ┌──────▼───────┐
              └─────┤   ROUTER     │  ← Continue / Replan / Finish
                    └──────┬───────┘
                           │ (finish)
                    ┌──────▼───────┐
                    │   OUTPUT     │  ← Format + return structured result
                    └──────────────┘
```

### State Schema

```python
class AgentState(TypedDict):
    # Input
    user_query: str

    # Planning
    plan: list[dict]          # [{step_id, description, tool_hint, status}]
    current_step_index: int

    # Execution
    intermediate_results: list[dict]  # Results from each executed step
    tool_calls: list[dict]            # Log of all tool invocations

    # Reflection
    reflection: str           # LLM evaluation of last step
    should_replan: bool       # Whether to go back to planner
    quality_score: float      # 0.0 - 1.0 score

    # Memory
    messages: list            # LangChain message history
    context_chunks: list[str] # Retrieved RAG chunks

    # Control
    iteration_count: int      # Guard against infinite loops
    max_iterations: int       # Default: 10
    status: str               # "planning" | "executing" | "reflecting" | "complete" | "error"

    # Output
    final_output: str         # Formatted final answer
```

---

## 🔧 Component Specifications

### 1. Planner (`core/planner.py`)

**Responsibility:** Given a user query + any retrieved context, produce a dynamic multi-step plan.

- Uses LLM with structured output (JSON mode) to generate plan steps
- Each step includes: `description`, `tool_hint` (which tool to use), `expected_output`
- Can be re-invoked if reflector triggers a replan
- Prompt template includes: user query, available tools, memory context

### 2. Executor (`core/executor.py`)

**Responsibility:** Execute the current plan step by invoking the appropriate tool.

- Reads `plan[current_step_index]`
- Uses tool registry to find and invoke the right tool
- Stores result in `intermediate_results`
- Handles tool errors gracefully (retry once, then mark step as failed)

### 3. Reflector (`core/reflector.py`)

**Responsibility:** After each step, evaluate whether the output is good enough.

- LLM-based evaluation: "Given the plan step and its output, rate quality 0-1 and explain"
- If quality < 0.5 → flag `should_replan = True`
- If quality >= 0.5 → proceed to next step
- After all steps complete → produce final quality assessment

### 4. Router (`core/router.py`)

**Responsibility:** Conditional edge logic for the graph.

- If `should_replan` → route back to PLANNER
- If more steps remain → route back to EXECUTOR
- If all steps done → route to OUTPUT
- If `iteration_count >= max_iterations` → force route to OUTPUT (safety)

### 5. Tool Registry (`tools/registry.py`)

**Responsibility:** Auto-discover and register all tools with metadata.

```python
@dataclass
class ToolSpec:
    name: str
    description: str
    function: Callable
    input_schema: dict
    output_schema: dict
```

- Tools are LangChain-compatible (`@tool` decorator or `BaseTool` subclass)
- Registry provides `get_tool(name)`, `list_tools()`, `get_tool_descriptions()`

### 6. Tools

| Tool | Source | Description |
|------|--------|-------------|
| `web_search` | Tavily API | Search the web for current information |
| `pdf_reader` | PyMuPDF / pdfplumber | Extract text from PDF files |
| `file_manager` | Built-in | Read/write files (notes, reports) |
| `code_executor` | RestrictedPython | Execute Python code safely |
| `vector_search` | FAISS | Semantic search over indexed documents |

### 7. RAG Pipeline (`rag/`)

- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2` (local, fast)
- **Chunking:** RecursiveCharacterTextSplitter (chunk_size=1000, overlap=200)
- **Index:** FAISS (flat L2 index for simplicity, upgradable to IVF)
- **Retrieval:** Top-k (k=5) similar chunks for a given query

### 8. Memory System (`memory/`)

- **Short-term:** LangChain `ConversationBufferWindowMemory` (last 10 messages)
- **Long-term:** FAISS index of past notes, research summaries, strategies
- **Unified interface:** `MemoryStore` class with `save()`, `recall(query)`, `clear()`

### 9. API Layer (`api/`)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/query` | POST | Submit a research query, get streaming response |
| `/upload` | POST | Upload PDF/document for RAG indexing |
| `/history` | GET | Get conversation history |
| `/notes` | GET | List saved notes and reports |
| `/health` | GET | Health check |

### 10. Output Formatter (`output/`)

- Structured Markdown output with sections, bullet points, sources
- Optional PDF export via `fpdf2` or `weasyprint`
- Source attribution for web search results

---

## 📋 Implementation Phases

### Phase 1: Foundation (Days 1-2)
- [x] Project scaffolding (dirs, pyproject.toml, etc.)
- [ ] Configuration system (`config/settings.py` with Pydantic)
- [ ] Logging setup
- [ ] State schema definition (`core/state.py`)
- [ ] Basic LangGraph skeleton (`core/graph.py`)

### Phase 2: Core Agent Loop (Days 3-5)
- [ ] Planner node with LLM
- [ ] Executor node (tool dispatch)
- [ ] Reflector node
- [ ] Router logic
- [ ] End-to-end test with mock tools

### Phase 3: Tools (Days 6-8)
- [ ] Tool registry system
- [ ] Web search tool (Tavily)
- [ ] PDF reader tool
- [ ] File manager tool
- [ ] Vector search tool

### Phase 4: RAG + Memory (Days 9-11)
- [ ] Embedding pipeline
- [ ] FAISS indexer
- [ ] Retriever
- [ ] Short-term memory
- [ ] Long-term memory with FAISS
- [ ] Document ingestion script

### Phase 5: API + Output (Days 12-14)
- [ ] FastAPI app with endpoints
- [ ] Request/response schemas
- [ ] Output formatter (Markdown)
- [ ] PDF export
- [ ] Streaming responses

### Phase 6: Testing + Polish (Days 15-17)
- [ ] Unit tests for all components
- [ ] Integration tests (full agent loop)
- [ ] Error handling hardening
- [ ] Documentation (README)
- [ ] CLI entry point

### Phase 7: Advanced (Optional, Days 18+)
- [ ] Multi-agent system (CrewAI integration)
- [ ] Autonomous mode (loop until task complete)
- [ ] Web UI (Streamlit or Gradio)

---

## ⚙️ Tech Stack — Exact Versions

| Package | Purpose | Version |
|---------|---------|---------|
| `langgraph` | Agent state machine | >=0.2.0 |
| `langchain` | LLM + tool abstractions | >=0.3.0 |
| `langchain-community` | Community integrations | >=0.3.0 |
| `langchain-ollama` | Ollama LLM provider | >=0.2.0 |
| `ollama` | Local LLM inference | >=0.4.0 |
| `faiss-cpu` | Vector similarity search | >=1.8.0 |
| `sentence-transformers` | Embeddings | >=3.0.0 |
| `fastapi` | Web API | >=0.115.0 |
| `uvicorn` | ASGI server | >=0.32.0 |
| `tavily-python` | Web search API | >=0.5.0 |
| `pymupdf` | PDF text extraction | >=1.24.0 |
| `pydantic` | Data validation | >=2.9.0 |
| `pydantic-settings` | Env-based settings | >=2.6.0 |
| `python-dotenv` | .env file loading | >=1.0.0 |
| `fpdf2` | PDF export | >=2.8.0 |
| `rich` | CLI pretty printing | >=13.0.0 |
| `structlog` | Structured logging | >=24.0.0 |

**Dev dependencies:**
| Package | Purpose |
|---------|---------|
| `pytest` | Testing |
| `pytest-asyncio` | Async test support |
| `httpx` | API testing |
| `ruff` | Linting + formatting |

---

## 🔒 Guardrails & Safety

1. **Max iterations:** Default 10, configurable. Hard stop at 15.
2. **Tool timeout:** Each tool call has a 30-second timeout.
3. **Code execution:** Sandboxed with RestrictedPython (no file system access, no network).
4. **Action logging:** Every tool call, LLM invocation, and state transition is logged.
5. **Graceful degradation:** If a tool fails, the agent notes the failure and proceeds.
6. **Input validation:** All API inputs validated with Pydantic.
7. **Rate limiting:** Web search capped at 10 calls per query.

---

## 🧠 LLM Configuration

**Primary Model:** Llama 3 / Mistral via Ollama (local)

```python
# settings.py
LLM_PROVIDER = "ollama"          # "ollama" | "openai" | "anthropic"
LLM_MODEL = "llama3"             # model name
LLM_BASE_URL = "http://localhost:11434"
LLM_TEMPERATURE = 0.3            # Low for reasoning tasks
LLM_MAX_TOKENS = 4096
```

**Embedding Model:** `all-MiniLM-L6-v2` (runs locally via sentence-transformers)

---

## 🚀 How to Run (Preview)

```bash
# 1. Install dependencies
uv sync

# 2. Set up environment
cp .env.example .env
# Edit .env with your API keys (TAVILY_API_KEY, etc.)

# 3. Start Ollama (separate terminal)
ollama serve
ollama pull llama3

# 4. Ingest documents (optional)
python scripts/ingest_documents.py --dir data/documents/

# 5. Run CLI
python scripts/run_agent.py "Analyze the latest AI trends and suggest a strategy"

# 6. Run API server
uvicorn src.research_agent.api.app:app --reload
```

---

## ✅ Success Criteria

| Criteria | Measurement |
|----------|-------------|
| Handles unseen tasks | Test with 5+ diverse queries |
| Dynamic tool selection | No hardcoded tool-to-task mapping |
| Structured output | Markdown with sections + sources |
| Self-correction | Replan triggered on bad quality |
| Memory works | Agent recalls past research |
| API functional | All endpoints respond correctly |
| <10s planning | Planner generates plan within 10s |
