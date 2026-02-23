from pydantic_settings import BaseSettings
from pydantic import ConfigDict

class Settings(BaseSettings):
    "Application settings."
    
    model_config = ConfigDict(env_file=".env")
    
    DATABASE_URL: str = "postgresql+psycopg2://traffic_user:traffic_pass@localhost:5432/traffic_db"

settings = Settings()