# MCP Chatbot

A terminal chatbot that retrieves information through MCP (Model Context Protocol) servers, with conversation memory.

## Tech stack
- Python
- mcp-use
- LangChain
- Groq (`openai/gpt-oss-20b`)

## MCP servers
- **Playwright:** browser automation
- **Airbnb:** listing search
- **DuckDuckGo:** web search

## Requirements
- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- Node.js (for `npx`)
- A [Groq API key](https://console.groq.com/keys)

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/KislayTinker/mcp-chatbot.git
   cd mcp-chatbot
   ```

2. Install dependencies:
   ```bash
   uv sync
   ```

3. Copy `.env.example` to `.env` and add your key:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. Run the chatbot:
   ```bash
   uv run app.py
   ```

## Commands
| Command | Action |
|---|---|
| `clear` | Reset conversation memory |
| `exit` or `quit` | Close the chatbot |
