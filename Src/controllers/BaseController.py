from helpers.config import settings, get_settings
import os
import string
import random # for generating random strings

class BaseController:
    # Constructor method that will be called when an instance of BaseController is created
    def __init__(self):
        self.app_settings: settings = get_settings()  # Get settings instance

        self.base_dir = os.path.dirname(os.path.dirname(__file__))
        self.file_dir = os.path.join(
            self.base_dir,
            "assets/files"
        )

    def generate_random_strings(self, length : int = 12):
        return "".join(random.choices(string.ascii_lowercase + string.digits, k=length))   # generate 12 char randomly 