import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles


app = FastAPI()

frontend_path = os.path.join(os.path.dirname(__file__), "../frontend")
app.mount("/frontend", StaticFiles(directory=frontend_path), name="frontend")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return FileResponse(os.path.join(frontend_path, "index.html"))


# Simple in-memory conversation
conversation_history = []

class Question(BaseModel):
    question: str

@app.post("/ask")
async def ask_question(q: Question):
    global conversation_history
    conversation_history.append({"role": "user", "content": q.question})

    prompt = f"""Insert prompt + relevant context data here.
"""

    # Placeholder for LLM call
    answer = "This is a placeholder answer. Replace with actual LLM API call."

    conversation_history.append({"role": "assistant", "content": answer})
    return {"answer": answer}
