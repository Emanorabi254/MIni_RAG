from fastapi import FastAPI
from dotenv import load_dotenv
load_dotenv(".env")

from routes import base

app = FastAPI() # take an object of FastAPI class

app.include_router(base.base_router)  # include the base router