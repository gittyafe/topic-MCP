"""Shared quiz logic: question generation and answer evaluation with Gemini.

Used by both the FastAPI backend (app.py) and the MCP server (mcp_server.py).
"""
import json
import os
import re

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = "gemini-2.5-flash"
MAX_OUTPUT_TOKENS = 65536

# Cost tracking: price per million tokens (USD) and a total budget.
RATE_QUESTIONS = 0.075
RATE_ANSWERS = 0.3
LIMIT_USD = 1.0
current_used = 0.0

_client = None


class BudgetExceededError(Exception):
    """Raised when the total spend on the model reaches LIMIT_USD."""


def get_client():
    global _client
    if _client is None:
        _client = genai.Client(api_key=os.getenv("GEMINI_KEY"))
    return _client


QUESTIONS_PROMPT = """Assume the role of a subject-matter expert.
Based on the topic provided, construct three well-formulated questions at progressively increasing levels of difficulty:

Easy: Assess fundamental comprehension (definitions, core principles).
Medium: Require application, structured reasoning, or multi-step problem solving.
Hard: Demand rigorous analysis, formal proof, critical evaluation, or synthesis of multiple concepts.

Additional requirements:
Questions must be precise, unambiguous, and academically rigorous.
Do not provide solutions or hints.
Ensure a clear and meaningful distinction between the three difficulty levels.

Topic: {topic}

Return ONLY valid JSON in this exact structure:

{{
"easy": "text",
"medium": "text",
"hard": "text"
}}

with no additional commentary, formatting, or text outside the JSON. The values should be the questions you generate only!
Your Answer should be in the language the question was asked!
"""

EVAL_PROMPT = """You are an objective and professional evaluator.
I will provide a question and a student's answer.

Your task is to evaluate whether the answer successfully addresses the question.
Evaluation criteria:
Accuracy and correctness
Completeness (did it fully answer the question?)
Clarity and structure
Depth of explanation (when relevant)

Your response must be returned only in valid JSON format with the following structure:
{{
"score": <integer from 0 to 10>,
"feedback": "<detailed feedback here>"
}}

Feedback requirements:
Begin with a brief, respectful compliment about what was done well.
Maintain a professional, calm, and encouraging tone.
Clearly explain any mistakes, missing elements, or inaccuracies.
Provide concrete suggestions for improvement.
End with a short encouraging sentence.
Do not include any text outside the JSON.
Your Answer should be in the language the Student Answer was answered (the language most of the answer was written in) - not necessarily the same as the question!
be more generous with the score if the answer is mostly correct but has minor issues, and more critical if the answer is mostly incorrect or missing key elements.

Question: {question}
Student Answer: {answer}"""


def extract_json(text):
    """Strip markdown code fences and return the first JSON object in the text."""
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)
    match = re.search(r"\{[\s\S]*\}", text)
    if match:
        return match.group(0).strip()
    raise ValueError("No JSON found in model response")


def _ask_model(prompt, rate):
    """Send a prompt to Gemini within the budget and return the parsed JSON answer."""
    global current_used
    client = get_client()

    input_tokens = client.models.count_tokens(model=MODEL, contents=prompt).total_tokens
    current_used += (input_tokens / 1_000_000) * rate
    if current_used >= LIMIT_USD:
        raise BudgetExceededError("budget exceeded!")

    # Output tokens left in the budget, capped at the model's maximum output length.
    remaining_tokens = min(int((LIMIT_USD - current_used) / RATE_ANSWERS * 1_000_000), MAX_OUTPUT_TOKENS)
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(max_output_tokens=remaining_tokens),
    )
    current_used += (response.usage_metadata.candidates_token_count / 1_000_000) * RATE_ANSWERS

    return json.loads(extract_json(response.text.strip()))


def generate_questions(topic: str) -> dict:
    """Return three questions about the topic: {"easy", "medium", "hard"}."""
    data = _ask_model(QUESTIONS_PROMPT.format(topic=topic), RATE_QUESTIONS)
    return {
        "easy": data.get("easy", ""),
        "medium": data.get("medium", ""),
        "hard": data.get("hard", ""),
    }


def evaluate_answer(question: str, answer: str) -> dict:
    """Return a 0-10 score and feedback for a student's answer: {"score", "feedback"}."""
    data = _ask_model(EVAL_PROMPT.format(question=question, answer=answer), RATE_QUESTIONS)
    return {
        "score": data.get("score", 0),
        "feedback": data.get("feedback", ""),
    }
