from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置"""
    
    # 基础配置
    APP_NAME: str = "RAG Enterprise Knowledge Base"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # API 配置
    API_PREFIX: str = "/api/v1"
    
    # 向量数据库配置
    CHROMA_DB_PATH: str = "./chroma_db"
    COLLECTION_NAME: str = "knowledge_base"
    
    # 嵌入模型配置
    EMBEDDING_MODEL: str = "BAAI/bge-small-zh-v1.5"
    EMBEDDING_DIMENSION: int = 512
    
    # LLM 配置
    LLM_PROVIDER: str = "openai"  # openai / qwen / chatglm
    LLM_API_KEY: Optional[str] = None
    LLM_BASE_URL: Optional[str] = None
    LLM_MODEL: str = "gpt-3.5-turbo"
    
    # 检索配置
    TOP_K: int = 3
    SCORE_THRESHOLD: float = 0.5
    
    # 文件上传配置
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    UPLOAD_DIR: str = "./uploads"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
