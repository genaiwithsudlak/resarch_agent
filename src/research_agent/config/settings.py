"""Environment configuration using Pydantic."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # LLM Configuration
    llm_provider: str = Field(default="ollama", description="LLM provider: ollama, openai, anthropic")
    llm_model: str = Field(default="llama3", description="Model name")
    llm_base_url: str = Field(default="http://localhost:11434", description="Base URL for LLM API")
    llm_temperature: float = Field(default=0.3, description="Temperature for generation")
    llm_max_tokens: int = Field(default=4096, description="Maximum tokens for generation")

    # API Keys
    tavily_api_key: str | None = Field(default=None, description="Tavily API key for web search")

    # Agent Settings
    max_iterations: int = Field(default=10, description="Maximum iterations for agent loop")

    # RAG Settings
    rag_chunk_size: int = Field(default=1000, description="Chunk size for document splitting")
    rag_chunk_overlap: int = Field(default=200, description="Chunk overlap for document splitting")
    rag_top_k: int = Field(default=5, description="Number of chunks to retrieve")
