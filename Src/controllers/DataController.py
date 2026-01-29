from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignals
from .ProjectController import ProjectController
import re  # import regex module
import os
class DataController(BaseController): # Here we put BaseController as parent class to inherit its properties
    def __init__(self):
        super().__init__()  # Call the constructor of the BaseController to initialize app_settings

        self.Scaled_Size = 1048576  # Convert MB to bytes as file.size returns the size in bytes

    def validate_uploaded_file(self, file: UploadFile) -> bool:

        # Validate file type
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False , ResponseSignals.FILE_TYPE_NOT_SUPPORTED.value # we add .value to get the string value of the enum
        
        # Validate file size

        if file.size > self.app_settings.FILE_MAX_SIZE * self.Scaled_Size:  
            return False , ResponseSignals.FILE_SIZE_EXCEEDED.value
        
        return True , ResponseSignals.FILE_VALIDATION_SUCCESS.value
    
    # preprocessing before storing any file applied on the file name
    def generate_unique_filename(self, origin_file_name : str, project_id : str) -> str:
        # Here we can add logic to generate a unique file name based on project_id and original file name
        
        random_key = self.generate_random_strings()
        project_path = ProjectController().get_project_path(project_id=project_id)

        cleaned_file_name = self.get_clean_file_name(
            origin_file_name = origin_file_name
        )

        new_file_path = os.path.join(
            project_path,
            random_key + "_" + cleaned_file_name
        )
        # Check if the file name already exists, if so generate a new random key and check again
        while os.path.exists(new_file_path):
            random_key = self.generate_random_strings()
            new_file_path = os.path.join(
                project_path,
                random_key + "_" + cleaned_file_name
            )
            
        return new_file_path

    # Apply regex to clean the original file name to remove any special characters
    def get_clean_file_name(self, origin_file_name : str)  -> str:   

        # remove any special characters , except underscore and dot
        cleaned_file_name = re.sub(r"[^\w.]", "", origin_file_name.strip())

        return cleaned_file_name