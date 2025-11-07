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
        results = db.execute(query, {"interest_query": f"%{interest}%"}).fetchall()
    else:
        query = text("SELECT latitude, longitude FROM users")
        results = db.execute(query).fetchall()
        
    db.close()
    

    users_list = [tuple(user) for user in results]
    
    return users_list 