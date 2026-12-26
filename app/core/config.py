from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings): 

    model_config =SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8"
    )



    DB_USERNAME:str = "root"
    DB_PASSWORD :str
    DB_HOST:str = "localhost"
    DB_PORT:int = 3306
    DB_NAME:str = "student_management_db"

settings = Settings()