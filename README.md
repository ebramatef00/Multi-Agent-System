# Smart Article Research & Publishing Pipeline

A multi-agent system built with **CrewAI** and **LiteLLM** (Google Gemini & OpenRouter support) that acts as a collaborative publishing team to research, analyze, write, and review articles.

## Overview

This project implements four specialized agents:
1. 🔍 **Research Agent:** Gathers raw information from the web.
2. 🧠 **Analyst Agent:** Synthesizes facts and identifies key themes.
3. ✍️ **Writer Agent:** Composes a compelling Markdown article.
4. 📝 **Editor Agent:** Reviews quality, structure, readability, and scores the draft.

## Prerequisites
- Python 3.11+
- API Keys: Google Gemini OR OpenRouter (e.g. Claude, Trinity)

## Setup Instructions

1. **Clone the repository and enter the directory.**
2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure your Environment:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your `GOOGLE_API_KEY` (or `OPENROUTER_API_KEY` if using `USE_OPENROUTER=true`).

## Usage Example

Run the main pipeline by supplying a topic:

```bash
python main.py "The Impact of AI on Healthcare in 2025"
```

If you don't supply a topic, the script will prompt you for one. The final polished article will be saved in the `output/` directory as a Markdown file.

## Architecture & Tools

- **WebSearchTool:** DuckDuckGo Web Search Integration
- **WebScraperTool:** Requests & BeautifulSoup4 for extracting body content
- **FileWriterTool:** Saves drafted articles
- **QualityCheckerTool:** Analyzes length and structure using `textstat`
