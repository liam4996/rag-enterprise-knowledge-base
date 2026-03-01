<template>
  <div class="documents">
    <el-container>
      <el-header>
        <h2>📄 文档管理</h2>
      </el-header>
      
      <el-main>
        <el-card>
          <el-upload
            drag
            :auto-upload="false"
            :on-change="handleFileChange"
            :accept="'.pdf,.docx,.md,.txt'"
          >
            <el-icon class="el-icon--upload"><upload-filled /></el-icon>
            <div class="el-upload__text">
              拖拽文件到此处或 <em>点击上传</em>
            </div>
            <template #tip>
              <div class="el-upload__tip">
                支持 PDF、Word、Markdown、TXT 格式，单个文件不超过 10MB
              </div>
            </template>
          </el-upload>
          
          <el-button type="primary" @click="handleUpload" style="margin-top: 20px;">
            开始上传
          </el-button>
        </el-card>
        
        <el-card style="margin-top: 20px;">
          <template #header>
            <div class="card-header">
              <span>文档列表</span>
              <el-input
                v-model="searchText"
                placeholder="搜索文档"
                style="width: 200px;"
                prefix-icon="Search"
              />
            </div>
          </template>
          
          <el-table :data="filteredDocuments" style="width: 100%">
            <el-table-column prop="filename" label="文件名" />
            <el-table-column prop="file_size" label="大小" width="100">
              <template #default="{ row }">
                {{ formatFileSize(row.file_size) }}
              </template>
            </el-table-column>
            <el-table-column prop="status" label="状态" width="100">
              <template #default="{ row }">
                <el-tag :type="getStatusType(row.status)">{{ row.status }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="upload_time" label="上传时间" width="180" />
            <el-table-column label="操作" width="150">
              <template #default="{ row }">
                <el-button size="small" @click="handleView(row)">查看</el-button>
                <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { UploadFilled } from '@element-plus/icons-vue'

const searchText = ref('')
const selectedFile = ref(null)
const documents = ref([
  {
    id: '1',
    filename: '员工手册.pdf',
    file_size: 2048576,
    upload_time: '2026-03-01 10:00:00',
    status: 'ready'
  },
  {
    id: '2',
    filename: '产品文档.md',
    file_size: 102400,
    upload_time: '2026-03-01 11:30:00',
    status: 'processing'
  }
])

const filteredDocuments = computed(() => {
  if (!searchText.value) return documents.value
  return documents.value.filter(doc =>
    doc.filename.toLowerCase().includes(searchText.value.toLowerCase())
  )
})

const formatFileSize = (bytes) => {
  if (bytes < 1024) return bytes + ' B'
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(2) + ' KB'
  return (bytes / 1024 / 1024).toFixed(2) + ' MB'
}

const getStatusType = (status) => {
  const types = {
    uploaded: 'info',
    processing: 'warning',
    ready: 'success',
    failed: 'danger'
  }
  return types[status] || 'info'
}

const handleFileChange = (file) => {
  selectedFile.value = file
}

const handleUpload = () => {
  if (!selectedFile.value) {
    ElMessage.warning('请先选择文件')
    return
  }
  ElMessage.success('文件上传成功（模拟）')
  selectedFile.value = null
}

const handleView = (row) => {
  ElMessage.info(`查看文档：${row.filename}`)
}

const handleDelete = (row) => {
  ElMessage.success(`删除文档：${row.filename}`)
}
</script>

<style scoped>
.documents {
  min-height: 100vh;
  background: #f5f7fa;
}

.el-header {
  background: white;
  padding: 20px;
  border-bottom: 1px solid #e4e7ed;
}

.el-main {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
