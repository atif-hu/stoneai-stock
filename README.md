# StoneAI Stock - Multi-Agentic Stock Market Analysis System

A modern multi-agentic AI system for stock market analysis, powered by LangGraph orchestrator and multiple specialized agents.

## Architecture

```
┌────────────────────────────────────────┐
│              User Interface             │
│ (chat, dashboard, alerts, notebooks)   │
└────────────────────────────────────────┘
                    ↓
┌────────────────────────────────────────┐
│          ORCHESTRATOR (LangGraph)       │
│ - Decides which agents to run           │
│ - Maintains global state                │
│ - Controls execution flow               │
└────────────────────────────────────────┘
        ↓            ↓             ↓
┌────────────┐ ┌─────────────┐ ┌──────────────┐
│ Market     │ │ News &       │ │ Quant / TA   │
│ Data Agent │ │ Sentiment    │ │ Analysis     │
│            │ │ Agent        │ │ Agent        │
└────────────┘ └─────────────┘ └──────────────┘
        ↓            ↓             ↓
┌────────────────────────────────────────┐
│      RETRIEVAL LAYER (Vector DB)        │
│ - OHLCV data                            │
│ - Financial statements                 │
│ - News, earnings calls, filings        │
└────────────────────────────────────────┘
```

## Technology Stack

- **Multi-agent orchestration**: LangGraph
- **Agent logic & tools**: LangChain
- **Vector DB**: TBD (Chroma, FAISS, or Weaviate)
- **Market data**: AlphaVantage API (modular design for Polygon, etc.)
- **LLM**: GPT-4 / Claude / Mixtral / Grok / DeepSeek
- **Time series analysis**: pandas, ta-lib, numpy

## Project Structure

```
stoneai-stock/
├── main.py                # Main entry point (run with: python main.py)
├── src/
│   ├── orchestrator/      # LangGraph orchestrator
│   ├── agents/            # Individual agents
│   │   ├── market_data/
│   │   ├── news_sentiment/
│   │   └── quant_ta/
│   ├── retrieval/         # Vector DB layer
│   └── utils/             # Utility functions
├── config/                # Configuration files
├── tests/                 # Test files
├── data/                  # Data storage (gitignored)
└── requirements.txt       # Python dependencies
```

## Getting Started

### Prerequisites

- Python 3.10+
- pip or poetry
- LangGraph Studio (optional, for visualization)

### Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application

```bash
# Run the main application
python main.py
```

Or use the graph directly in your own Python code:

```python
from src.orchestrator.graph import app

result = app.invoke({
    "user_query": "Analyze AAPL stock",
    "symbol": "AAPL",
    "market_data": None,
    "news_sentiment": None,
    "quant_analysis": None,
    "final_analysis": None
})
```

### Configuration

1. Copy `env.example` to `.env`
2. Fill in your API keys and configuration

### Tracing with LangSmith (No Downloads Required!)

LangGraph automatically supports LangSmith tracing when environment variables are set. This allows you to monitor and debug your agents in real-time.

**Setup:**

1. **Add LangSmith credentials to `.env`**:
   ```bash
   LANGSMITH_TRACING=true
   LANGSMITH_ENDPOINT=https://api.smith.langchain.com
   LANGSMITH_API_KEY=your_langsmith_api_key_here
   LANGSMITH_PROJECT=your-project-name
   ```

2. **Run your graph** - Tracing happens automatically with ANY Python file that uses your graph:
   ```python
   # Any Python file - tracing works automatically!
   from src.orchestrator.graph import app
   
   result = app.invoke({
       "user_query": "Analyze AAPL stock",
       "symbol": "AAPL",
       "market_data": None,
       "news_sentiment": None,
       "quant_analysis": None,
       "final_analysis": None
   })
   ```
   
   Or use the test script if you want:
   ```bash
   python scripts/test_tracing.py
   ```

3. **View traces** in the LangSmith dashboard (web browser):
   - ⚠️ **Note**: Traces are NOT visible in your terminal/console
   - Traces are sent automatically to LangSmith servers in the background
   - Visit: https://smith.langchain.com/
   - Navigate to your project to see execution traces
   - View graph structure, state at each node, and execution flow

**No code changes needed** - LangGraph automatically detects the environment variables and sends traces to LangSmith.

### Visualizing with LangGraph Studio

1. **Install LangGraph Studio**: Download from [LangGraph Studio](https://blog.langchain.com/langgraph-studio-the-first-agent-ide/)

2. **Open in Studio**:
   - Launch LangGraph Studio
   - Open this project directory
   - The graph will be automatically visualized

3. **View and Debug**:
   - See the graph structure visually
   - Inspect state at each node
   - Run and debug workflows interactively

The `langgraph.json` file is already configured for you.

## Development Status

🚧 This project is in early development. Basic graph structure is ready for LangGraph Studio visualization.

