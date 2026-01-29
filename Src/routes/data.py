from fastapi import FastAPI, APIRouter, Depends , UploadFile
import os
from helpers.config import settings, get_settings
from controllers import DataController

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

    return {
        "is_valid": is_valid,
        "result_signal": result_signal
        }