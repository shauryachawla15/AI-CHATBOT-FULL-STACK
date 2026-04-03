import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = "postgresql://postgres:sha123@localhost:9000/chatbot_db"

engine = create_engine(DATABASE_URL)

# TEST CONNECTION
try:
    with engine.connect() as conn:
        print("Database connected successfully!")
except Exception as e:
    print("Error:", e)