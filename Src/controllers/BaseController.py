from helpers.config import settings, get_settings

class BaseController:
    # Constructor method that will be called when an instance of BaseController is created
    def __init__(self):
        self.app_settings: settings = get_settings()  # Get settings instance