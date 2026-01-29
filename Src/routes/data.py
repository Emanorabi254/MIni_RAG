from fastapi import FastAPI, APIRouter, Depends , UploadFile , status # status here as enum that will contain all the status code
import os
from helpers.config import settings, get_settings
from controllers import DataController , ProjectController
from fastapi.responses import JSONResponse # to send custom json response using FastAPI status codes
import aiofiles
from models import ResponseSignals
import logging

logger = logging.getLogger("uvicorn.error")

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

    data_controller = DataController() # Create an instance of DataController to use its methods
    is_valid, result_signal = data_controller.validate_uploaded_file(file = file)

    if not is_valid:
        # Return a JSON response indicating failure with appropriate status code
       return JSONResponse(
           status_code = status.HTTP_400_BAD_REQUEST,
           content = {
               "signal" : result_signal
           }
       )
    
    # If the file is valid, proceed to save it using ProjectController
    project_dir_path =ProjectController().get_project_path(project_id = project_id)
    file_path = data_controller.generate_unique_filename(
        origin_file_name= file.filename,
        project_id= project_id
    )
   
   
    # Save the uploaded file asynchronously using aiofiles
    try:
        async with aiofiles.open(file_path, "wb") as f: # Open the file in write-binary mode so that it can handle all file types video , image , pdf , text , etc
            while chunk := await file.read(APP_settings.FILE_DEFAULT_CHUNK_SIZE):  # Read the file in chunks
                await f.write(chunk)  # Write the content to the destination file
    except Exception as e:
        logger.error(f"Error while Uploading file: {e}")
        return JSONResponse(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            content = {
                "signal" : ResponseSignals.FILE_UPLOADED_FAILED.value,
            }
        )
    # Need to return a signal
    return JSONResponse(
        content ={
            "signal" : ResponseSignals.FILE_UPLOADED_SUCCESSFULLY.value
        }
    )