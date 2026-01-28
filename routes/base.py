from fastapi import FastAPI , APIRouter

base_router =APIRouter()

@base_router.get("/")
def welcome():
    return{
        "message": "Hello, Amona! Welcome to Mini_RAG application."
    }