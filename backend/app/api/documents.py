"""
文档管理 API
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os

from app.core.config import settings

router = APIRouter()


class DocumentInfo(BaseModel):
    """文档信息"""
    id: str
    filename: str
    file_size: int
    upload_time: str
    status: str  # uploaded, processing, ready, failed


class UploadResponse(BaseModel):
    """上传响应"""
    success: bool
    document_id: str
    message: str


@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """
    上传文档
    
    - **file**: 文档文件 (支持 PDF, DOCX, MD, TXT)
    """
    # 验证文件类型
    allowed_extensions = {".pdf", ".docx", ".md", ".txt"}
    file_ext = os.path.splitext(file.filename)[1].lower()
    
    if file_ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"不支持的文件类型，仅支持：{', '.join(allowed_extensions)}"
        )
    
    # 验证文件大小
    contents = await file.read()
    if len(contents) > settings.MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"文件大小超过限制 ({settings.MAX_FILE_SIZE / 1024 / 1024}MB)"
        )
    
    # TODO: 实现文件保存和向量处理逻辑
    document_id = "doc_001"  # 占位符
    
    return UploadResponse(
        success=True,
        document_id=document_id,
        message="文档上传成功，正在处理..."
    )


@router.get("/list", response_model=List[DocumentInfo])
async def list_documents(
    skip: int = 0,
    limit: int = 20,
    status: Optional[str] = None
):
    """获取文档列表"""
    # TODO: 实现文档列表查询
    return []


@router.get("/{document_id}", response_model=DocumentInfo)
async def get_document(document_id: str):
    """获取文档详情"""
    # TODO: 实现文档详情查询
    raise HTTPException(status_code=404, detail="文档不存在")


@router.delete("/{document_id}")
async def delete_document(document_id: str):
    """删除文档"""
    # TODO: 实现文档删除
    return {"success": True, "message": "文档已删除"}
