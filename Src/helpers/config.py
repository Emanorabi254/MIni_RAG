from pydantic_settings import BaseSettings , SettingsConfigDict

class settings(BaseSettings):
    # Define configuration variables for validation and type checking
    APP_NAME : str
    APP_VERSION : str
    OPENAI_API_KEY : str

    model_config = SettingsConfigDict(env_file = ".env") # The path of .env file  to help pydantic load the variables

def get_settings():
    return settings() # Returns an instance of the settings class