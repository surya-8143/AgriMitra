"""
Application Configuration Settings
"""
from pydantic_settings import BaseSettings
from typing import List
from functools import lru_cache


# Placeholder secret: allowed only when DEBUG is on (enforced at startup in main.py)
DEFAULT_JWT_SECRET = "your-secret-key-change-in-production"


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    database_url: str = "postgresql+asyncpg://postgres:password@localhost:5432/crop_diagnosis"
    
    # JWT Configuration
    jwt_secret_key: str = DEFAULT_JWT_SECRET
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    otp_expire_minutes: int = 5
    
    # Storage
    upload_dir: str = "./uploads"
    max_file_size_mb: int = 10
    cloudinary_cloud_name: str = ""
    cloudinary_api_key: str = ""
    cloudinary_api_secret: str = ""
    cloudinary_secure: bool = True
    cloudinary_folder: str = "crop_diagnosis"
    
    # CORS
    allowed_origins: str = "http://localhost:3000,http://localhost:8080"
    
    # App Settings
    app_name: str = "AI Crop Disease Diagnosis System"
    debug: bool = False  # never default to debug: it exposes error details and opens CORS

    # Demo accounts (admin, farmers, experts) and their sample questions.
    # For local use only: the logins are published in the README.
    seed_demo_accounts: bool = False
    demo_admin_password: str = ""  # required when seed_demo_accounts is on

    # Redis Cache
    redis_url: str = ""              # e.g. redis://localhost:6379/0 — leave empty to disable
    redis_max_connections: int = 10  # connection pool size

    # Cache TTLs (seconds) — tune per feature type
    cache_ttl_encyclopedia: int = 86400  # 24 h — static reference data (crops/diseases/pests)
    cache_ttl_trending: int = 900        # 15 min — expert trending diseases
    cache_ttl_admin_dashboard: int = 300 # 5 min — admin overview metrics
    cache_ttl_admin_metrics: int = 60    # 1 min — admin daily chart data

    # External APIs
    agmarknet_api_key: str = ""
    agmarknet_api_url: str = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"

    # Server-side keys for the assistant and weather proxies (never shipped to clients)
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"
    openweather_api_key: str = ""

    # Email / OTP delivery
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_username: str = ""
    smtp_password: str = ""
    smtp_from_email: str = ""
    smtp_from_name: str = "AI Crop Disease Diagnosis"
    smtp_use_tls: bool = True
    smtp_use_ssl: bool = False

    # Render keep-alive
    # Set to your Render service URL, e.g. https://your-app.onrender.com
    # Leave empty locally — the ping task will simply not start.
    render_external_url: str = ""
    
    @property
    def cors_origins(self) -> List[str]:
        """Parse CORS origins from comma-separated string."""
        # In debug mode, allow all origins (for Flutter web dev on random ports)
        if self.debug:
            return ["*"]
        return [o.strip() for o in self.allowed_origins.split(",") if o.strip()]
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
