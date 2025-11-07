# File: backend/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import SessionLocal, User
from sqlalchemy import text

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/v1/users/heatmap")
def get_users(interest: str = None):
    db = SessionLocal()
    
    if interest and interest != "all":
        query = text("SELECT latitude, longitude FROM users WHERE interests LIKE :interest_query")
        # 'results' is a list of special SQLAlchemy Row objects
        results = db.execute(query, {"interest_query": f"%{interest}%"}).fetchall()
    else:
        query = text("SELECT latitude, longitude FROM users")
        # 'results' is a list of special SQLAlchemy Row objects
        results = db.execute(query).fetchall()
        
    db.close()
    
    # ---
    # -> THIS IS THE FIX <--
    # Manually convert the 'Row' objects into a simple list of (lat, lng) tuples.
    # This new list is perfectly JSON-serializable.
    # ---
    users_list = [tuple(user) for user in results]
    
    return users_list # <- Return the new, simple list