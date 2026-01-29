from pydantic_settings import BaseSettings , SettingsConfigDict

class settings(BaseSettings):
    # Define configuration variables for validation and type checking
    APP_NAME : str
    APP_VERSION : str
    OPENAI_API_KEY : str

    class config:
        env_file = ".env" # The path of .env file 

def get_settings():
    return settings() # Returns an instance of the settings class