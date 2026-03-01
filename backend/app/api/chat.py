"""
问答 API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import time

router = APIRouter()


class ChatMessage(BaseModel):
    """聊天消息"""
    role: str  # user, assistant, system
    content: str


class ChatRequest(BaseModel):
    """问答请求"""
    query: str
    top_k: int = 3
    stream: bool = False


class SourceDocument(BaseModel):
    """来源文档"""
    id: str
    filename: str
    content: str
    score: float


class ChatResponse(BaseModel):
    """问答响应"""
    answer: str
    sources: List[SourceDocument]
    query_time: float


@router.post("/query", response_model=ChatResponse)
async def chat_query(request: ChatRequest):
    """
    知识库问答
    
    - **query**: 用户问题
    - **top_k**: 检索文档数量
    - **stream**: 是否流式响应
    """
    start_time = time.time()
    
    # TODO: 实现 RAG 核心逻辑
    # 1. 向量化用户问题
    # 2. 检索相似文档
    # 3. 构建 Prompt
    # 4. 调用 LLM 生成答案
    
    query_time = time.time() - start_time
    
    return ChatResponse(
        answer="这是一个示例回答。实际实现将基于检索到的文档内容生成答案。",
        sources=[],
        query_time=query_time
    )


@router.post("/chat")
async def chat_stream(request: ChatRequest):
    """
    流式问答（SSE）
    
    适用于长回答场景，实时返回生成内容
    """
    # TODO: 实现 SSE 流式响应
    raise HTTPException(status_code=501, detail="流式响应暂未实现")


@router.get("/history")
async def get_chat_history(
    session_id: Optional[str] = None,
    limit: int = 20
):
    """获取聊天历史"""
    # TODO: 实现历史记录查询
    return []
