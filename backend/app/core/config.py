from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """应用配置：全部经环境变量注入（开发技术文档 12.2），禁止硬编码密钥。"""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "qimu-api"
    app_version: str = "0.1.0"
    app_env: str = "local"
    default_lang: str = "zh-CN"
    supported_langs: tuple[str, ...] = ("zh-CN", "en", "ja", "ko", "de", "fr", "es")

    api_v1_prefix: str = "/api/v1"
    database_url: str = "postgresql+asyncpg://qimu:qimu_dev_pwd@localhost:5432/qimu"
    redis_url: str = "redis://localhost:6379/0"
    elasticsearch_url: str = "http://localhost:9200"

    jwt_secret: str = "change-me-in-prod"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 120
    refresh_token_expire_days: int = 7

    oss_endpoint: str = "http://localhost:9000"
    oss_access_key: str = ""
    oss_secret_key: str = ""
    oss_bucket: str = "qimu-media"

    smtp_host: str = ""
    smtp_port: int = 465
    smtp_user: str = ""
    smtp_password: str = ""
    sms_provider: str = ""
    sms_key: str = ""

    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost",
    ]


@lru_cache
def get_settings() -> Settings:
    return Settings()
