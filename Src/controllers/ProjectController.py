# This file for the logic for creating the files named as the number of project_id  in directory files in assets directory
from fastapi import UploadFile
from .BaseController import BaseController
from models import ResponseSignals
import os

class ProjectController(BaseController):
    def __init__(self):
        super().__init__()

    def get_project_path(self, project_id: str) -> str:    # What's constant is that all files will be stored in assets/files/ directory and the variable part is the project_id so we can make this constant path in the BaseController to be used by all controllers
        project_dir = os.path.join(
            self.file_dir,
            project_id
        )

        # Nead to check if the directory exists, if not create it
        if not os.path.exists(project_dir):
            os.makedirs(project_dir) # create the directory if it does not exist

        return project_dir