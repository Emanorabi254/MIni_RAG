from fastapi import FastAPI

app = FastAPI() # take an object of FastAPI class

@app.get("/welcome")  # decorator to tell FastAPI that the function is to be registered as welcome

def welcome():
    return{
        "message": "Hello, World! Welcome to Mini_RAG application."
    }

