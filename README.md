# AI Question Generator & Evaluator

**Authors:** Michal Haimovich & Gitty Yafe

An AI-powered system that accepts a study topic, generates three questions at progressive difficulty levels (easy, medium, hard), and lets the user submit answers. The system then evaluates each answer and returns a score (0–10) with detailed, structured feedback.

The quiz is available both as a web app (FastAPI + Streamlit) and as an **MCP server** that AI agents can call as tools.

## Libraries and Technologies

**Backend**

- **FastAPI** – framework for building the API server.
- **google-genai** – the official client library for Google's Gemini models (using `gemini-2.5-flash`).
- **slowapi** – rate limiting to protect the server from abuse (5 requests per minute).
- **python-dotenv** – loads environment variables (like the API key) from a `.env` file.
- **MCP Python SDK** – exposes the quiz as tools for AI agents.

**Frontend**

- **Streamlit** – interactive Python-based user interface.
- **requests** – sends HTTP requests from the frontend to the FastAPI backend.

## Project Structure

| File | Purpose |
|------|---------|
| `quiz_core.py` | Shared logic: prompts, Gemini calls, JSON parsing, token-cost tracking with a budget limit |
| `app.py` | FastAPI backend (`/chat_topic`, `/chat_answers`) |
| `frontend.py` | Streamlit UI |
| `mcp_server.py` | MCP server exposing `create_quiz` and `grade_answer` |
| `find.py` | Helper script that lists the Gemini models available for your key (not part of the app) |

## How to Run

**1. Install dependencies**

```bash
pip install -r requirements.txt
```

**2. Environment setup** – create a `.env` file in the project folder with your Google API key:

```
GEMINI_KEY=your_api_key_here
```

**3. Run the backend server**

```bash
uvicorn app:app --reload
```

The server runs on port 8000 (http://127.0.0.1:8000).

**4. Run the frontend UI** – in a new terminal window:

```bash
streamlit run frontend.py
```

A browser window opens automatically with the UI.

## MCP Server (use the quiz from AI agents)

The quiz is also available as an **MCP server**, so AI agents such as Claude Code or Claude Desktop can call it as tools:

- `create_quiz(topic)` – generates three questions (easy, medium, hard) about a topic.
- `grade_answer(question, answer)` – returns a 0–10 score and detailed feedback.

The shared logic lives in `quiz_core.py` and is used by both the FastAPI backend (`app.py`) and the MCP server (`mcp_server.py`). It also tracks token costs and stops when the budget is reached.

Run it with the MCP Inspector:

```bash
mcp dev mcp_server.py
```

Add it to Claude Code:

```bash
claude mcp add quiz -- python /full/path/to/mcp_server.py
```

Then ask the agent, for example: "Make me a quiz on recursion and grade my answer".
