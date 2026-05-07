from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    openai_api_key: str = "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"
    pinecone_api_key: str = "pcsk_6BKXec_S66vKfNbyvZAyQejtPibcRRQxqvSiQNF8YYXzoRqhPa1iTCPrMyAnmcuNxiHjBx"

    pinecone_index_name: str = "documind"

    class Config:
        env_file = ".env"


settings = Settings()