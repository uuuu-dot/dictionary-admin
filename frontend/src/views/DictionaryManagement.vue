<template>
  <div class="dictionary-management">
    <!-- 搜索和筛选区域 -->
    <el-card class="search-card">
      <el-form :model="searchForm" :inline="true" class="search-form">
        <el-form-item label="关键词">
          <el-input
            v-model="searchForm.search"
            placeholder="请输入关键词"
            clearable
            style="width: 200px"
          />
        </el-form-item>
        <el-form-item label="字典名称">
          <el-input
            v-model="searchForm.name"
            placeholder="请输入字典名称"
            clearable
            style="width: 200px"
          />
        </el-form-item>
        <el-form-item label="状态">
          <el-select
            v-model="searchForm.status"
            placeholder="请选择"
            clearable
            style="width: 150px"
          >
            <el-option label="启用" :value="true" />
            <el-option label="禁用" :value="false" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :icon="Search" @click="handleSearch">
            查询
          </el-button>
          <el-button :icon="Refresh" @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <!-- 操作按钮区域 -->
    <el-card class="action-card">
      <div class="action-bar">
        <el-button type="primary" :icon="Plus" @click="handleAdd">
          添加
        </el-button>
        <div class="action-icons">
          <el-icon class="action-icon" @click="handleRefresh">
            <Refresh />
          </el-icon>
          <el-icon class="action-icon" @click="handleSearch">
            <Search />
          </el-icon>
        </div>
      </div>
    </el-card>

    <!-- 数据表格 -->
    <el-card class="table-card">
      <el-table
        v-loading="loading"
        :data="tableData"
        border
        stripe
        style="width: 100%"
      >
        <el-table-column type="index" label="序号" width="80" align="center" />
        <el-table-column prop="name" label="字典名称" min-width="200" />
        <el-table-column prop="code" label="字典编号" min-width="200" />
        <el-table-column prop="status" label="状态" width="100" align="center">
          <template #default="{ row }">
            <el-switch
              v-model="row.status"
              @change="handleStatusChange(row)"
            />
          </template>
        </el-table-column>
        <el-table-column prop="sort_order" label="排序" width="100" align="center" />
        <el-table-column label="操作" width="250" align="center" fixed="right">
          <template #default="{ row }">
            <el-button
              type="primary"
              link
              size="small"
              @click="handleEdit(row)"
            >
              编辑
            </el-button>
            <el-button
              type="danger"
              link
              size="small"
              @click="handleDelete(row)"
            >
              删除
            </el-button>
            <el-button
              type="info"
              link
              size="small"
              @click="handleConfig(row)"
            >
              字典配置
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <!-- 分页 -->
      <div class="pagination">
        <div class="pagination-info">
          <span>共{{ total }}条</span>
          <el-select
            v-model="pageSize"
            style="width: 100px; margin-left: 10px"
            @change="handlePageSizeChange"
          >
            <el-option label="10条/页" :value="10" />
            <el-option label="20条/页" :value="20" />
            <el-option label="50条/页" :value="50" />
            <el-option label="100条/页" :value="100" />
          </el-select>
        </div>
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :total="total"
          :page-sizes="[10, 20, 50, 100]"
          layout="prev, pager, next"
          @current-change="handlePageChange"
        />
        <div class="pagination-goto">
          <span>前往</span>
          <el-input-number
            v-model="gotoPage"
            :min="1"
            :max="totalPages || 1"
            style="width: 80px; margin: 0 5px"
            @keyup.enter="handleGotoPage"
          />
          <span>页</span>
        </div>
      </div>
    </el-card>

    <!-- 添加/编辑对话框 -->
    <el-dialog
      v-model="dialogVisible"
      :title="dialogTitle"
      width="600px"
      @close="handleDialogClose"
    >
      <el-form
        ref="formRef"
        :model="formData"
        :rules="formRules"
        label-width="100px"
      >
        <el-form-item label="字典名称" prop="name">
          <el-input v-model="formData.name" placeholder="请输入字典名称" />
        </el-form-item>
        <el-form-item label="字典编号" prop="code">
          <el-input
            v-model="formData.code"
            placeholder="请输入字典编号（小写字母、数字、下划线）"
            :disabled="!!formData.id"
          />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-switch v-model="formData.status" />
        </el-form-item>
        <el-form-item label="排序" prop="sort_order">
          <el-input-number
            v-model="formData.sort_order"
            :min="0"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input
            v-model="formData.description"
            type="textarea"
            :rows="3"
            placeholder="请输入描述信息"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <!-- 字典配置对话框 -->
    <el-dialog
      v-model="configDialogVisible"
      title="字典配置"
      width="800px"
    >
      <DictionaryConfig :dictionary-id="currentDictionaryId" />
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Refresh, Plus } from '@element-plus/icons-vue'
import {
  getDictionaryList,
  createDictionary,
  updateDictionary,
  deleteDictionary,
  toggleDictionaryStatus,
} from '@/api/dictionary'
import DictionaryConfig from '@/components/DictionaryConfig.vue'

// 搜索表单
const searchForm = reactive({
  search: '',
  name: '',
  status: null,
})

// 表格数据
const tableData = ref([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(20)
const gotoPage = ref(1)

const totalPages = computed(() => {
  const pages = Math.ceil(total.value / pageSize.value)
  return pages > 0 ? pages : 1
})

// 对话框
const dialogVisible = ref(false)
const configDialogVisible = ref(false)
const currentDictionaryId = ref(null)
const formRef = ref(null)
const formData = reactive({
  id: null,
  name: '',
  code: '',
  status: true,
  sort_order: 0,
  description: '',
})

const dialogTitle = computed(() => (formData.id ? '编辑字典' : '添加字典'))

// 表单验证规则
const formRules = {
  name: [{ required: true, message: '请输入字典名称', trigger: 'blur' }],
  code: [
    { required: true, message: '请输入字典编号', trigger: 'blur' },
    {
      pattern: /^[a-z][a-z0-9_]*$/,
      message: '字典编号只能包含小写字母、数字和下划线，且必须以字母开头',
      trigger: 'blur',
    },
  ],
}

// 获取字典列表
const fetchDictionaryList = async () => {
  loading.value = true
  try {
    const params = {
      page: currentPage.value,
    }

    if (searchForm.search) {
      params.search = searchForm.search
    }
    if (searchForm.name) {
      params.name = searchForm.name
    }
    if (searchForm.status !== null && searchForm.status !== '') {
      params.status = searchForm.status
    }

    const response = await getDictionaryList(params)
    
    // DRF 分页响应格式
    if (response && response.results !== undefined) {
      tableData.value = response.results || []
      total.value = response.count || 0
    } else if (Array.isArray(response)) {
      // 非分页响应格式（数组）
      tableData.value = response
      total.value = response.length
    } else {
      // 空响应
      tableData.value = []
      total.value = 0
    }
    
    // 更新 gotoPage 确保不超出范围
    const maxPage = totalPages.value
    if (gotoPage.value > maxPage) {
      gotoPage.value = maxPage
    }
    if (gotoPage.value < 1) {
      gotoPage.value = 1
    }
  } catch (error) {
    console.error('获取字典列表失败:', error)
    tableData.value = []
    total.value = 0
  } finally {
    loading.value = false
  }
}

// 搜索
const handleSearch = () => {
  currentPage.value = 1
  fetchDictionaryList()
}

// 重置
const handleReset = () => {
  searchForm.search = ''
  searchForm.name = ''
  searchForm.status = null
  handleSearch()
}

// 刷新
const handleRefresh = () => {
  fetchDictionaryList()
}

// 添加
const handleAdd = () => {
  Object.assign(formData, {
    id: null,
    name: '',
    code: '',
    status: true,
    sort_order: 0,
    description: '',
  })
  dialogVisible.value = true
}

// 编辑
const handleEdit = (row) => {
  Object.assign(formData, {
    id: row.id,
    name: row.name,
    code: row.code,
    status: row.status,
    sort_order: row.sort_order,
    description: row.description || '',
  })
  dialogVisible.value = true
}

// 删除
const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm('确定要删除该字典吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning',
    })

    await deleteDictionary(row.id)
    ElMessage.success('删除成功')
    fetchDictionaryList()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除失败:', error)
    }
  }
}

// 状态切换
const handleStatusChange = async (row) => {
  try {
    await toggleDictionaryStatus(row.id)
    ElMessage.success('状态更新成功')
  } catch (error) {
    row.status = !row.status // 恢复原状态
    console.error('状态更新失败:', error)
  }
}

// 字典配置
const handleConfig = (row) => {
  currentDictionaryId.value = row.id
  configDialogVisible.value = true
}

// 提交表单
const handleSubmit = async () => {
  if (!formRef.value) return

  try {
    await formRef.value.validate()

    if (formData.id) {
      await updateDictionary(formData.id, formData)
      ElMessage.success('更新成功')
    } else {
      await createDictionary(formData)
      ElMessage.success('创建成功')
    }

    dialogVisible.value = false
    fetchDictionaryList()
  } catch (error) {
    if (error !== false) {
      console.error('提交失败:', error)
    }
  }
}

// 对话框关闭
const handleDialogClose = () => {
  formRef.value?.resetFields()
}

// 分页变化
const handlePageChange = (page) => {
  currentPage.value = page
  gotoPage.value = page
  fetchDictionaryList()
}

// 每页条数变化
const handlePageSizeChange = () => {
  currentPage.value = 1
  fetchDictionaryList()
}

// 跳转页面
const handleGotoPage = () => {
  const targetPage = Math.max(1, Math.min(gotoPage.value, totalPages.value))
  if (targetPage >= 1 && targetPage <= totalPages.value) {
    currentPage.value = targetPage
    gotoPage.value = targetPage
    fetchDictionaryList()
  } else {
    gotoPage.value = currentPage.value
  }
}

// 初始化
onMounted(() => {
  fetchDictionaryList()
})
</script>

<style lang="scss" scoped>
.dictionary-management {
  .search-card {
    margin-bottom: 20px;

    .search-form {
      margin: 0;
    }
  }

  .action-card {
    margin-bottom: 20px;

    .action-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;

      .action-icons {
        display: flex;
        gap: 10px;

        .action-icon {
          font-size: 20px;
          cursor: pointer;
          color: #606266;

          &:hover {
            color: #409eff;
          }
        }
      }
    }
  }

  .table-card {
    .pagination {
      margin-top: 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;

      .pagination-info {
        display: flex;
        align-items: center;
      }

      .pagination-goto {
        display: flex;
        align-items: center;
      }
    }
  }
}
</style>

