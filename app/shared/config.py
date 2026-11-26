from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = ""
    cloudinary_enabled: bool = False
    cloudinary_cloud_name: str = ""
    cloudinary_api_key: str = ""
    cloudinary_api_secret: str = ""
    gemini_api_key: str = ""
    gemini_model: str = ""
    gemini_timeout_seconds: float = 20.0
    outbox_publisher_enabled: bool = False
    loan_consumer_enabled: bool = False
    rabbitmq_url: str = ""
    rabbitmq_exchange: str = "lendup.domain.events"
    loans_service_url: str = ""
    loans_service_token: str = ""
    evidence_loans_service_token: str = ""
    reservations_service_url: str = ""
    reservations_service_token: str = ""
    firebase_project_id: str = ""

    identity_service_url: str = ""
    identity_service_token: str = ""
