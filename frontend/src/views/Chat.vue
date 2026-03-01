<template>
  <div class="chat">
    <el-container>
      <el-header>
        <h2>💬 智能问答</h2>
      </el-header>
      
      <el-main>
        <div class="chat-container">
          <div class="messages" ref="messagesContainer">
            <div
              v-for="(message, index) in messages"
              :key="index"
              :class="['message', message.role]"
            >
              <div class="message-content">
                <div class="message-avatar">
                  <el-icon v-if="message.role === 'user'"><User /></el-icon>
                  <el-icon v-else><ChatLineRound /></el-icon>
                </div>
                <div class="message-text">
                  {{ message.content }}
                  <div v-if="message.sources && message.sources.length" class="sources">
                    <h4>参考文档：</h4>
                    <ul>
                      <li v-for="(source, i) in message.sources" :key="i">
                        {{ source.filename }} (相似度：{{ (source.score * 100).toFixed(1) }}%)
                      </li>
                    </ul>
                  </div>
                </div>
              </div>
            </div>
            
            <div v-if="loading" class="message assistant">
              <div class="message-content">
                <div class="message-avatar">
                  <el-icon><ChatLineRound /></el-icon>
                </div>
                <div class="message-text">
                  <el-skeleton :rows="2" animated />
                </div>
              </div>
            </div>
          </div>
          
          <div class="input-area">
            <el-input
              v-model="inputMessage"
              type="textarea"
              :rows="2"
              placeholder="输入你的问题..."
              @keyup.enter.exact="handleSend"
              :disabled="loading"
            />
            <el-button type="primary" @click="handleSend" :loading="loading">
              发送
            </el-button>
          </div>
        </div>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, nextTick } from 'vue'
import { User, ChatLineRound } from '@element-plus/icons-vue'

const inputMessage = ref('')
const loading = ref(false)
const messages = ref([
  {
    role: 'assistant',
    content: '你好！我是企业知识库助手，可以回答关于公司文档的问题。请问有什么可以帮你的？'
  }
])

const messagesContainer = ref(null)

const scrollToBottom = async () => {
  await nextTick()
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

const handleSend = async () => {
  if (!inputMessage.value.trim() || loading.value) return
  
  const userMessage = inputMessage.value.trim()
  messages.value.push({
    role: 'user',
    content: userMessage
  })
  
  inputMessage.value = ''
  loading.value = true
  await scrollToBottom()
  
  // 模拟 API 调用
  setTimeout(() => {
    messages.value.push({
      role: 'assistant',
      content: '这是一个示例回答。实际实现将连接后端 RAG 服务，基于检索到的文档内容生成答案。',
      sources: [
        { filename: '员工手册.pdf', score: 0.85 },
        { filename: '产品文档.md', score: 0.72 }
      ]
    })
    loading.value = false
    scrollToBottom()
  }, 1000)
}
</script>

<style scoped>
.chat {
  min-height: 100vh;
  background: #f5f7fa;
}

.el-header {
  background: white;
  padding: 20px;
  border-bottom: 1px solid #e4e7ed;
}

.el-main {
  padding: 0;
}

.chat-container {
  height: calc(100vh - 60px);
  display: flex;
  flex-direction: column;
}

.messages {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
}

.message {
  margin-bottom: 20px;
}

.message-content {
  display: flex;
  align-items: flex-start;
  max-width: 80%;
}

.message.user .message-content {
  margin-left: auto;
  flex-direction: row-reverse;
}

.message-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: #667eea;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  flex-shrink: 0;
}

.message-text {
  padding: 12px 16px;
  border-radius: 12px;
  background: white;
  margin: 0 10px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.message.user .message-text {
  background: #667eea;
  color: white;
}

.sources {
  margin-top: 10px;
  padding-top: 10px;
  border-top: 1px solid #eee;
  font-size: 0.85em;
}

.sources h4 {
  margin-bottom: 5px;
  color: #666;
}

.sources ul {
  margin-left: 15px;
  color: #888;
}

.input-area {
  padding: 20px;
  background: white;
  border-top: 1px solid #e4e7ed;
  display: flex;
  gap: 10px;
}

.input-area :deep(.el-textarea) {
  flex: 1;
}
</style>
