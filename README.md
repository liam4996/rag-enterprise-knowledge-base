# RAG Enterprise Knowledge Base 🚀

基于检索增强生成（RAG）的企业知识库问答系统

## 📋 项目简介

本项目是一个面向企业场景的智能知识库问答系统，利用 RAG（Retrieval-Augmented Generation）技术，实现对企业内部文档的智能检索和问答。

### 核心功能

- 📄 **多格式文档支持** - PDF、Word、Markdown、TXT 等
- 🔍 **智能语义检索** - 基于向量嵌入的语义搜索
- 💬 **自然语言问答** - 结合 LLM 的精准回答
- 📊 **可视化界面** - 简洁易用的 Web 界面
- 🔐 **权限管理** - 企业级文档访问控制

## 🛠️ 技术栈

| 模块 | 技术 |
|------|------|
| 后端 | Python + FastAPI |
| 向量数据库 | Chroma / Milvus |
| 嵌入模型 | BGE / text2vec |
| LLM | Qwen / ChatGLM / OpenAI |
| 前端 | Vue3 + Element Plus |
| 文档解析 | LangChain + Unstructured |

## 📁 项目结构

```
rag-enterprise-knowledge-base/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── api/            # API 路由
│   │   ├── core/           # 核心配置
│   │   ├── models/         # 数据模型
│   │   ├── services/       # 业务逻辑
│   │   └── utils/          # 工具函数
│   ├── requirements.txt
│   └── main.py
├── frontend/                # 前端界面
│   ├── src/
│   ├── package.json
│   └── vite.config.js
├── docs/                    # 项目文档
├── tests/                   # 测试用例
├── docker-compose.yml       # Docker 编排
└── README.md
```

## 🚀 快速开始

### 环境要求

- Python 3.9+
- Node.js 18+
- Docker & Docker Compose (可选)

### 本地开发

```bash
# 1. 克隆项目
git clone git@github.com:liam4996/rag-enterprise-knowledge-base.git
cd rag-enterprise-knowledge-base

# 2. 启动后端
cd backend
pip install -r requirements.txt
python main.py

# 3. 启动前端
cd frontend
npm install
npm run dev
```

### Docker 部署

```bash
docker-compose up -d
```

## 📖 核心原理

```
用户问题 → 向量化 → 检索相似文档 → 构建 Prompt → LLM 生成 → 返回答案
           ↑                                    ↑
       嵌入模型                            大语言模型
```

## 🎯 面试亮点

1. **完整的技术闭环** - 从文档解析到问答的全流程
2. **性能优化** - 向量索引、缓存策略、流式响应
3. **工程实践** - Docker 部署、CI/CD、单元测试
4. **业务理解** - 企业场景的权限管理和审计日志

## 📝 开发日志

- [ ] 项目初始化
- [ ] 后端核心功能
- [ ] 前端界面
- [ ] 性能优化
- [ ] 部署文档

## 👤 作者

**liam4996** - 2026 春招面试项目

## 📄  License

MIT License
