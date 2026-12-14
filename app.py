from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address

from quiz_core import BudgetExceededError, evaluate_answer, generate_questions

app = FastAPI()
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows any UI to connect
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/chat_topic")
@limiter.limit("5/minute")
async def chat_topic(request: Request):
    data_req = await request.json()
    try:
        return generate_questions(data_req.get("topic", ""))
    except BudgetExceededError as e:
        raise HTTPException(status_code=429, detail=str(e))


@app.post("/chat_answers")
@limiter.limit("5/minute")
async def chat_answers(request: Request):
    data_req = await request.json()
    item = data_req.get("question", {})
    try:
        return evaluate_answer(item.get("question", ""), item.get("answer", ""))
    except BudgetExceededError as e:
        raise HTTPException(status_code=429, detail=str(e))
