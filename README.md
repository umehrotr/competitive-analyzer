# Competitive Analyzer

An AI-powered competitive analysis tool using Claude's API to research, analyze, and generate executive reports on competitors.

## Features

- **Research Agent**: Gathers detailed information about competitors including products, pricing, technology, and market positioning
- **Analysis Agent**: Processes research data and identifies threats, opportunities, and strategic recommendations
- **Report Agent**: Creates polished executive-ready reports
- **Streaming Support**: Real-time streaming output for research queries
- **Prompt Caching**: Optimized for repeated analysis with cached context

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/competitive-analyzer.git
cd competitive-analyzer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Anthropic API key:
```bash
export ANTHROPIC_API_KEY="your-api-key"
```

Or create a `.env` file:
```
ANTHROPIC_API_KEY=your-api-key
```

## Usage

### Full Analysis Pipeline

```bash
python competitive_analyzer.py
```

This will prompt you for:
- Competitor name (default: Shopify)
- Your company name (default: Amazon)

The tool will then run all three agents and save results to:
- `competitive_analysis_<competitor>.md` - Markdown report
- `competitive_analysis_<competitor>.json` - JSON data

### Streaming Research

```bash
python streaming_analyzer.py
```

This runs the research agent with real-time streaming output.

## Architecture

The system uses a multi-agent approach:

1. **Research Agent** → Gathers raw competitive intelligence
2. **Analysis Agent** → Synthesizes insights and recommendations  
3. **Report Agent** → Formats into executive deliverable

## License

MIT

