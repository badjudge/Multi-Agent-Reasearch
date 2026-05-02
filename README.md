# 🔬 Deep Research Agent

A multi-agent AI research pipeline that automatically searches the web, scrapes content, writes a structured report, and critiques it — with two UI options: **Streamlit** (Python) and **Node.js + Express** (JavaScript).

---

## 🧠 How It Works

```
User Input (Topic)
       │
       ▼
┌─────────────────┐
│  Search Agent   │  ── Uses Tavily/web search tool to find recent sources
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Reader Agent   │  ── Picks the best URL and scrapes full content
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Writer Chain   │  ── Synthesises everything into a structured report
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Critic Chain   │  ── Reviews the report, scores it, suggests improvements
└─────────────────┘
```

All agents are powered by **Mistral AI** via `langchain-mistralai`.

---

## 📁 Project Structure

```
Multi agent/
│
├── agent.py          # LLM, agents, and chains definitions
├── pipeline.py       # Orchestrates the 4-step pipeline
├── tools.py          # web_search and scrape_web tool definitions
│
├── app.py            # Streamlit UI
│
├── app.js            # Node.js + Express UI
├── runner.py         # Python subprocess runner (used by app.js)
│
├── .env              # API keys (never commit this)
├── requirements.txt  # Python dependencies
└── package.json      # Node dependencies
```

---

## ⚙️ Setup

### 1. Clone / download the project

```bash
cd "Multi agent"
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API keys

Create a `.env` file in the project root:

```env
MISTRAL_API_KEY=your_mistral_api_key
TAVILY_API_KEY=your_tavily_api_key
```

> Get your keys at [mistral.ai](https://mistral.ai) and [tavily.com](https://tavily.com)

---

## 🚀 Running the App

### Option A — Streamlit (Python UI)

```bash
streamlit run app.py
```

Opens at **http://localhost:8501**

---

### Option B — Node.js (JavaScript UI)

Install Node dependencies first (one time):

```bash
npm install express
```

Then run:

```bash
node app.js
```

Opens at **http://localhost:3000**

> Make sure your Python virtual environment is activated before running Node,  
> so that `python` in the terminal points to your `.venv` Python.

---

## 🧩 Agent & Chain Details

### `agent.py`

| Component | Type | Description |
|---|---|---|
| `llm` | `ChatMistralAI` | Mistral Small 2506 model |
| `build_search_agent()` | LangGraph agent | Uses `web_search` tool |
| `build_reader_agent()` | LangGraph agent | Uses `scrape_web` tool |
| `writter_chain` | LCEL chain | Prompt → LLM → lambda parser |
| `critic_prompt_chain` | LCEL chain | Prompt → LLM → lambda parser |

> **Note:** Output parsers use `lambda x: x.content` instead of `StrOutputParser()`  
> to avoid a Pydantic v1/v2 version conflict.

### `pipeline.py`

Runs the 4 steps in sequence and returns a `state` dict:

```python
state = {
    "search_result":   str,   # raw search output
    "scraped_content": str,   # scraped webpage content
    "report":          str,   # final written report
    "feedback":        str,   # critic score and suggestions
}
```

---

## 📦 Requirements

### Python (`requirements.txt`)

```
langchain
langchain-mistralai
langchain-community
langgraph
tavily-python
python-dotenv
streamlit
requests
beautifulsoup4
```

### Node.js

```
express
```

---

## 🐛 Common Errors & Fixes

| Error | Cause | Fix |
|---|---|---|
| `Unexpected message type: System` | Capital `"System"` in `ChatPromptTemplate` | Use lowercase `"system"` |
| `Invalid model: mistral-smal-2506` | Typo in model name | Change to `"mistral-small-2506"` |
| `BaseModel.__init__() takes 1 positional argument` | Pydantic v1/v2 conflict with `StrOutputParser` | Replace with `lambda x: x.content` |
| `KeyError: search_results` | Key name mismatch in pipeline | Use `search_result` (no trailing `s`) |
| `critic_prompt_chain` missing variable | Critic prompt needs `topic` + `report` | Pass both keys in `.invoke({...})` |

---

## 🖥️ UI Comparison

| Feature | Streamlit (`app.py`) | Node.js (`app.js`) |
|---|---|---|
| Language | Python | JavaScript |
| Pipeline call | Direct import | Subprocess via `runner.py` |
| Live step updates | `st.empty()` placeholders | Server-Sent Events (SSE) |
| Results display | `st.tabs` | JS tab switching |
| Download report | `st.download_button` | Blob URL download |
| Port | 8501 | 3000 |

---

## 📝 License

MIT — free to use and modify.
