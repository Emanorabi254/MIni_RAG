from fastapi import FastAPI , APIRouter , Depends
import os
from helpers.config import get_settings , settings

base_router =APIRouter(
    prefix="/api_v1",
    tags= ["Base"]
)

@base_router.get("/")
def welcome(APP_Settings: settings =Depends(get_settings)):
    
    #APP_Settings = get_settings() # Get settings instance
   
    app_name = APP_Settings.APP_NAME
    app_version = APP_Settings.APP_VERSION

    return{
        "app_name":app_name,
        "app_version":app_version,
    }