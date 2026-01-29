from helpers.config import settings, get_settings
import os

class BaseController:
    # Constructor method that will be called when an instance of BaseController is created
    def __init__(self):
        self.app_settings: settings = get_settings()  # Get settings instance

        self.base_dir = os.path.dirname(os.path.dirname(__file__))
        self.file_dir = os.path.join(
            self.base_dir,
            "assets/files"
        )