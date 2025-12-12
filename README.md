# FAB Financial Analysis Multi-Agent System

A production-ready multi-agent system for analyzing First Abu Dhabi Bank's (FAB) public financial statements with multi-hop reasoning, financial calculations, and comprehensive insights.

## Features

- **Multi-Agent Architecture**: Specialized agents for planning, retrieval, calculation, and synthesis
- **Multi-Hop Reasoning**: Handles questions requiring information from multiple documents
- **Financial Calculations**: ROE, ROA, growth rates, ratios with full calculation tracing
- **Temporal Reasoning**: Cross-quarter and cross-year comparisons
- **Source Citation**: Every answer includes verified source references
- **Hallucination Prevention**: Built-in guardrails against fabricated data

## Quick Start

### Prerequisites

- Python 3.11+
- OpenAI API key (or Anthropic API key)

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd fab-financial-agent
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

5. **Set up the vector database:**
   ```bash
   python main.py --setup
   ```

### Usage

**Interactive Mode:**
```bash
python main.py
```

**Single Query:**
```bash
python main.py --query "What was FAB's net profit for Q4 2023?"
```

**Run Evaluation:**
```bash
python main.py --evaluate
```

**Show System Info:**
```bash
python main.py --info
```

## Example Queries

The system handles various types of financial analysis queries:

### Simple Factual
- "What was FAB's net profit for Q4 2023?"
- "Who is the Group Chief Financial Officer of FAB?"

### Multi-Hop Reasoning
- "What was the year-over-year percentage change in Net Profit between Q3 2023 and Q3 2024?"
- "Compare FAB's loan-to-deposit ratio between Q4 2022 and Q4 2023."

### Calculations
- "Calculate FAB's Return on Equity (ROE) for Q4 2023."
- "What is the compound annual growth rate (CAGR) of FAB's net profit from 2021 to 2023?"

### Temporal Comparisons
- "How has FAB's ROE trended over the last 6 quarters?"
- "What is the quarter-over-quarter growth trend for FAB's revenue in 2023?"

## Project Structure

```
fab-financial-agent/
├── main.py                     # Entry point and CLI
├── requirements.txt            # Python dependencies
├── pyproject.toml             # Project configuration
├── .env.example               # Environment template
├── ARCHITECTURE.md            # Architecture documentation
├── README.md                  # This file
│
├── src/
│   └── fab_financial_agent/
│       ├── config.py          # Configuration management
│       ├── data_loader.py     # ChromaDB data setup
│       │
│       ├── agents/
│       │   ├── orchestrator.py # LangGraph workflow
│       │   └── state.py        # Agent state management
│       │
│       ├── tools/
│       │   ├── calculator.py   # Financial calculations
│       │   ├── retriever.py    # Document retrieval
│       │   └── temporal.py     # Date/period reasoning
│       │
│       └── evaluation/
│           ├── test_cases.py   # 20+ test cases
│           ├── metrics.py      # Evaluation metrics
│           └── runner.py       # Evaluation runner
│
├── chroma_data/               # Vector database (auto-created)
└── attached_assets/           # Source financial documents
```

## Configuration

Edit `.env` to configure the system:

```env
# LLM Provider (openai or anthropic)
LLM_PROVIDER=openai
LLM_MODEL=gpt-4o-mini

# API Keys
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here

# Agent Settings
MAX_ITERATIONS=10
RETRIEVAL_TOP_K=5
```

## Evaluation

The system includes 20+ test cases across categories:

- **Simple Factual**: Single-document queries
- **Multi-Hop**: Cross-document reasoning
- **Calculation**: Financial ratio computations
- **Temporal Comparison**: Trend analysis
- **Out-of-Scope**: Proper refusal handling

Run evaluation:
```bash
python main.py --evaluate
```

This generates:
- `evaluation_report.json`: Detailed results
- `EVALUATION_REPORT.md`: Markdown summary

## Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed documentation including:
- System architecture diagrams
- Component descriptions
- Data flow
- Cost estimations
- Scalability considerations

## Technology Stack

| Component | Technology |
|-----------|------------|
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| Vector Database | ChromaDB |
| LLM Provider | OpenAI / Anthropic |
| Embeddings | OpenAI text-embedding-3-small |
| CLI Interface | Rich |

## Cost Estimation

Using GPT-4o-mini:
- **Per Query**: ~$0.002
- **1,000 queries/day**: ~$60/month

## Known Limitations

- Only analyzes FAB documents in the corpus
- Cannot access real-time market data
- Cannot predict future performance
- Cannot compare with competitor banks

## License

This project is for educational and assessment purposes.

## Author

AI Engineer Assignment for FAB (First Abu Dhabi Bank)

---

*For detailed technical documentation, see [ARCHITECTURE.md](ARCHITECTURE.md)*
