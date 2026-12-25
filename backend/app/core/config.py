from pydantic_settings import SettingsConfigDict,BaseSettings

class Settings(BaseSettings):
    APP_NAME:str
    APP_VERSION:str
    DEBUG:bool

    SECRET_KEY:str

    DATABASE_URL:str

    model_config=SettingsConfigDict(
        env_file=".env",
        case_sensitive=True
    )
settings=Settings()