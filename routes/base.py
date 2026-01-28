from fastapi import FastAPI , APIRouter

base_router =APIRouter(
    prefix="/api_v1",
    tags= ["Base"]
)

@base_router.get("/")
def welcome():
    return{
        "message": "Hello, Amona! Welcome to Mini_RAG application."
    }