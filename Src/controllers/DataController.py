from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignals

class DataController(BaseController): # Here we put BaseController as parent class to inherit its properties
    def __init__(self):
        super().__init__()  # Call the constructor of the BaseController to initialize app_settings

        self.Scaled_Size = 1048576  # Convert MB to bytes as file.size returns the size in bytes

    def validate_uploaded_file(self, file: UploadFile) -> bool:

        # Validate file type
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False , ResponseSignals.FILE_TYPE_NOT_SUPPORTED.value # we add .value to get the string value of the enum
        
        # Validate file size

        if file.size > self.app_settings.FILE_ALLOWED_SIZE * self.Scaled_Size:  
            return False , ResponseSignals.FILE_SIZE_EXCEEDED.value
        
        return True , ResponseSignals.FILE_VALIDATION_SUCCESS.value