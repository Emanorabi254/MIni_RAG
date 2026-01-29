from fastapi import FastAPI, APIRouter, Depends , UploadFile , status # status here as enum that will contain all the status code
import os
from helpers.config import settings, get_settings
from controllers import DataController
from fastapi.responses import JSONResponse # to send custom json response using FastAPI status codes

data_router = APIRouter(
    prefix = "/api_v1/data",
    tags = ["api_v1", "data"],
)

@data_router.post("/upload/{project_id}")
async def upload_file(project_id : str, file : UploadFile,
                       APP_settings : settings = Depends(get_settings) ):
    

    # Here We should add logic to handle the uploaded file, such as saving it to a specific location,
    # validating its type and size based on APP_settings.FILE_ALLOWED_TYPES and APP_settings.FILE_ALLOWED_SIZE
    # As it's a logic , It should be implemented in the controller directory and here we just call that function

    # Create an instance of DataController to use its methods
    is_valid, result_signal =DataController().validate_uploaded_file(file = file)

    if not is_valid:
        # Return a JSON response indicating failure with appropriate status code
       return JSONResponse(
           status_code = status.HTTP_400_BAD_REQUEST,
           content = {
               "signal" : result_signal
           }
       )