from pydantic_settings import BaseSettings , SettingsConfigDict

class settings(BaseSettings):
    # Define configuration variables for validation and type checking
    APP_NAME : str
    APP_VERSION : str
    OPENAI_API_KEY : str
    # for dealing with file uploads    
    FILE_ALLOWED_TYPES : list
    FILE_MAX_SIZE : int
    
    # for Divide the files into chunks
    FILE_DEFAULT_CHUNK_SIZE : int

    model_config = SettingsConfigDict(env_file = ".env") # The path of .env file  to help pydantic load the variables

def get_settings():
    return settings() # Returns an instance of the settings class