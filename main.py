
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from FastAPI"}

@app.get("/users")
def get_users():
    return [
        {"id": 1, "name": "Emna"},
        {"id": 2, "name": "Ali"}
    ]

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"id": user_id, "name": "User"}


#uvicorn main:app --reload