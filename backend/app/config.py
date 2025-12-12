from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Dvizh Posts Backend"
    debug: bool = True
    database_url: str = "sqlite:///./dvizhPosts.db"
    cors_origins: list[str] = ["*"]
    static_dir: str = "static"
    images_dir: str = "static/images"

    class Config:
        env_file = ".env"

settings = Settings()