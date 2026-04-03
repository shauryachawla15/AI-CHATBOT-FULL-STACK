# 💬 AI Chatbot (Full Stack)

A session-based chatbot built using FastAPI, PostgreSQL, and a simple frontend.

## 🚀 Features
- User onboarding (name, email, phone)
- Input validation
- Session-based conversation
- Chat history stored in PostgreSQL
- Interactive UI with chat bubbles
- REST API using FastAPI

## 🛠️ Tech Stack
- Python (FastAPI)
- PostgreSQL
- SQLAlchemy
- HTML, CSS, JavaScript

## ⚙️ How it works
1. User opens chatbot UI
2. Backend assigns session_id
3. Bot asks predefined questions
4. Validates user inputs
5. Stores all chats in database
6. Enables free conversation

## ▶️ Run Locally

```bash
uvicorn app:app --reload
