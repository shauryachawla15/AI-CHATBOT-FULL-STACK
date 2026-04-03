from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uuid
from sqlalchemy import text
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from database import engine
from utils import is_valid_email, is_valid_phone
from llm import get_bot_reply

app = FastAPI()
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/")
def serve_frontend():
    return FileResponse("frontend/index.html")
# Allow frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

session_state = {}

class ChatRequest(BaseModel):
    session_id: str = None
    message: str

def save_chat(session_id, sender, message):
    with engine.connect() as conn:
        conn.execute(
            text("INSERT INTO chats (session_id, sender, message) VALUES (:s, :sen, :m)"),
            {"s": session_id, "sen": sender, "m": message}
        )
        conn.commit()

@app.post("/chat")
def chat(req: ChatRequest):

    # NEW USER
    if not req.session_id or req.session_id == "null":
        session_id = str(uuid.uuid4())
        session_state[session_id] = {"step": "name"}

        reply = "Hi! 👋 Welcome. What is your name?"

        save_chat(session_id, "bot", reply)

        return {"session_id": session_id, "reply": reply}

    session_id = req.session_id
    user_msg = req.message

    # safety
    if session_id not in session_state:
        session_state[session_id] = {"step": "name"}

    save_chat(session_id, "user", user_msg)

    step = session_state[session_id]["step"]

    # FLOW
    if step == "name":
        session_state[session_id]["name"] = user_msg
        session_state[session_id]["step"] = "email"
        reply = "Enter your email:"

    elif step == "email":
        if not is_valid_email(user_msg):
            reply = "❌ Invalid email. Try again:"
        else:
            session_state[session_id]["email"] = user_msg
            session_state[session_id]["step"] = "phone"
            reply = "Enter your 10-digit phone number:"

    elif step == "phone":
        if not is_valid_phone(user_msg):
            reply = "❌ Invalid phone number. Try again:"
        else:
            session_state[session_id]["phone"] = user_msg
            session_state[session_id]["step"] = "chat"
            reply = "You're all set! Start chatting 😊"

    else:
        if "bye" in user_msg.lower():
            reply = "Goodbye! 👋"
        else:
            reply = get_bot_reply(user_msg)

    save_chat(session_id, "bot", reply)

    return {"session_id": session_id, "reply": reply}