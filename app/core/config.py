from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import ConfigDict, EmailStr

class Settings(BaseSettings):
    app_title: str
    database_url: str
    secret: str = 'SECRET'
    first_superuser_email: Optional[EmailStr] = None
    first_superuser_password: Optional[str] = None

    model_config = ConfigDict(env_file='.env', extra='ignore')


settings = Settings()