"""MCP server that exposes the quiz as tools for AI agents (Claude Code, Claude Desktop and others).

Run and inspect:   mcp dev mcp_server.py
Add to Claude Code: claude mcp add quiz -- python /full/path/to/mcp_server.py
"""
from mcp.server.mcpserver import MCPServer

from quiz_core import evaluate_answer, generate_questions

mcp = MCPServer("quiz")


@mcp.tool()
def create_quiz(topic: str) -> dict:
    """Generate three questions about a study topic, at increasing difficulty (easy, medium, hard).

    Use this when the user wants to practice or be tested on a topic.
    Returns a JSON object with the keys "easy", "medium" and "hard".
    """
    return generate_questions(topic)


@mcp.tool()
def grade_answer(question: str, answer: str) -> dict:
    """Grade a student's answer to a question.

    Returns a JSON object with "score" (an integer from 0 to 10) and "feedback"
    (detailed, encouraging feedback with concrete suggestions for improvement).
    """
    return evaluate_answer(question, answer)


if __name__ == "__main__":
    mcp.run()
