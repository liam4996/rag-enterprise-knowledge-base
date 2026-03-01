<template>
  <div class="home">
    <el-container>
      <el-header>
        <h1>🚀 RAG 企业知识库</h1>
        <p>基于检索增强生成的智能问答系统</p>
      </el-header>
      
      <el-main>
        <el-row :gutter="20">
          <el-col :span="8">
            <el-card shadow="hover" class="feature-card" @click="$router.push('/documents')">
              <el-icon :size="40"><Document /></el-icon>
              <h3>文档管理</h3>
              <p>上传和管理企业文档</p>
            </el-card>
          </el-col>
          
          <el-col :span="8">
            <el-card shadow="hover" class="feature-card" @click="$router.push('/chat')">
              <el-icon :size="40"><ChatDotRound /></el-icon>
              <h3>智能问答</h3>
              <p>基于知识库的智能问答</p>
            </el-card>
          </el-col>
          
          <el-col :span="8">
            <el-card shadow="hover" class="feature-card">
              <el-icon :size="40"><DataAnalysis /></el-icon>
              <h3>数据分析</h3>
              <p>查看使用统计和分析</p>
            </el-card>
          </el-col>
        </el-row>
        
        <el-card class="intro-card" style="margin-top: 20px;">
          <h2>📖 项目介绍</h2>
          <p>本项目是一个面向企业场景的智能知识库问答系统，利用 RAG（Retrieval-Augmented Generation）技术，实现对企业内部文档的智能检索和问答。</p>
          
          <h3 style="margin-top: 20px;">🎯 核心功能</h3>
          <ul>
            <li>多格式文档支持（PDF、Word、Markdown、TXT）</li>
            <li>基于向量嵌入的语义搜索</li>
            <li>结合 LLM 的精准回答</li>
            <li>简洁易用的 Web 界面</li>
          </ul>
          
          <h3 style="margin-top: 20px;">🛠️ 技术栈</h3>
          <el-tag v-for="tech in technologies" :key="tech" style="margin: 5px;">{{ tech }}</el-tag>
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { Document, ChatDotRound, DataAnalysis } from '@element-plus/icons-vue'

const technologies = [
  'FastAPI', 'Vue3', 'LangChain', 'ChromaDB', 
  'Sentence Transformers', 'Docker'
]
</script>

<style scoped>
.home {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.el-header {
  text-align: center;
  color: white;
  padding: 40px 20px;
}

.el-header h1 {
  margin-bottom: 10px;
  font-size: 2.5em;
}

.el-header p {
  font-size: 1.2em;
  opacity: 0.9;
}

.el-main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.feature-card {
  text-align: center;
  cursor: pointer;
  transition: transform 0.3s;
  margin-bottom: 20px;
}

.feature-card:hover {
  transform: translateY(-5px);
}

.feature-card h3 {
  margin: 15px 0 10px;
  color: #333;
}

.feature-card p {
  color: #666;
  font-size: 0.9em;
}

.intro-card {
  background: rgba(255, 255, 255, 0.95);
}

.intro-card h2 {
  color: #667eea;
  margin-bottom: 15px;
}

.intro-card h3 {
  color: #333;
}

.intro-card ul {
  margin-left: 20px;
  color: #666;
}

.intro-card li {
  margin: 8px 0;
}
</style>
