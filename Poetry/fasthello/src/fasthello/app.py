# src/fasthello/app.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"hello": "world", "message": "This is my first FastAPI program!", "status": "success"}