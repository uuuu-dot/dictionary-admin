<template>
  <div class="dictionary-config">
    <div class="config-header">
      <el-button type="primary" :icon="Plus" @click="handleAddItem">
        添加字典项
      </el-button>
    </div>

    <el-table
      v-loading="loading"
      :data="itemList"
      border
      stripe
      style="width: 100%"
    >
      <el-table-column type="index" label="序号" width="80" align="center" />
      <el-table-column prop="label" label="标签" min-width="150" />
      <el-table-column prop="value" label="值" min-width="150" />
      <el-table-column prop="status" label="状态" width="100" align="center">
        <template #default="{ row }">
          <el-switch
            v-model="row.status"
            @change="handleItemStatusChange(row)"
          />
        </template>
      </el-table-column>
      <el-table-column prop="sort_order" label="排序" width="100" align="center" />
      <el-table-column label="操作" width="150" align="center">
        <template #default="{ row }">
          <el-button
            type="primary"
            link
            size="small"
            @click="handleEditItem(row)"
          >
            编辑
          </el-button>
          <el-button
            type="danger"
            link
            size="small"
            @click="handleDeleteItem(row)"
          >
            删除
          </el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 字典项编辑对话框 -->
    <el-dialog
      v-model="itemDialogVisible"
      :title="itemDialogTitle"
      width="500px"
      @close="handleItemDialogClose"
    >
      <el-form
        ref="itemFormRef"
        :model="itemFormData"
        :rules="itemFormRules"
        label-width="80px"
      >
        <el-form-item label="标签" prop="label">
          <el-input v-model="itemFormData.label" placeholder="请输入标签" />
        </el-form-item>
        <el-form-item label="值" prop="value">
          <el-input v-model="itemFormData.value" placeholder="请输入值" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-switch v-model="itemFormData.status" />
        </el-form-item>
        <el-form-item label="排序" prop="sort_order">
          <el-input-number
            v-model="itemFormData.sort_order"
            :min="0"
            style="width: 100%"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="itemDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleItemSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, watch, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'
import {
  getDictionaryItemList,
  createDictionaryItem,
  updateDictionaryItem,
  deleteDictionaryItem,
  toggleDictionaryItemStatus,
} from '@/api/dictionary'

const props = defineProps({
  dictionaryId: {
    type: Number,
    required: true,
  },
})

const loading = ref(false)
const itemList = ref([])

// 对话框
const itemDialogVisible = ref(false)
const itemFormRef = ref(null)
const itemFormData = reactive({
  id: null,
  dictionary: props.dictionaryId,
  label: '',
  value: '',
  status: true,
  sort_order: 0,
})

const itemDialogTitle = computed(() =>
  itemFormData.id ? '编辑字典项' : '添加字典项'
)

// 表单验证规则
const itemFormRules = {
  label: [{ required: true, message: '请输入标签', trigger: 'blur' }],
  value: [{ required: true, message: '请输入值', trigger: 'blur' }],
}

// 获取字典项列表
const fetchItemList = async () => {
  if (!props.dictionaryId) return

  loading.value = true
  try {
    const response = await getDictionaryItemList({
      dictionary_id: props.dictionaryId,
    })
    itemList.value = response.results || response
  } catch (error) {
    console.error('获取字典项列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 添加字典项
const handleAddItem = () => {
  Object.assign(itemFormData, {
    id: null,
    dictionary: props.dictionaryId,
    label: '',
    value: '',
    status: true,
    sort_order: 0,
  })
  itemDialogVisible.value = true
}

// 编辑字典项
const handleEditItem = (row) => {
  Object.assign(itemFormData, {
    id: row.id,
    dictionary: props.dictionaryId,
    label: row.label,
    value: row.value,
    status: row.status,
    sort_order: row.sort_order,
  })
  itemDialogVisible.value = true
}

// 删除字典项
const handleDeleteItem = async (row) => {
  try {
    await ElMessageBox.confirm('确定要删除该字典项吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning',
    })

    await deleteDictionaryItem(row.id)
    ElMessage.success('删除成功')
    fetchItemList()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除失败:', error)
    }
  }
}

// 状态切换
const handleItemStatusChange = async (row) => {
  try {
    await toggleDictionaryItemStatus(row.id)
    ElMessage.success('状态更新成功')
  } catch (error) {
    row.status = !row.status
    console.error('状态更新失败:', error)
  }
}

// 提交表单
const handleItemSubmit = async () => {
  if (!itemFormRef.value) return

  try {
    await itemFormRef.value.validate()

    if (itemFormData.id) {
      await updateDictionaryItem(itemFormData.id, itemFormData)
      ElMessage.success('更新成功')
    } else {
      await createDictionaryItem(itemFormData)
      ElMessage.success('创建成功')
    }

    itemDialogVisible.value = false
    fetchItemList()
  } catch (error) {
    if (error !== false) {
      console.error('提交失败:', error)
    }
  }
}

// 对话框关闭
const handleItemDialogClose = () => {
  itemFormRef.value?.resetFields()
}

// 监听字典ID变化
watch(
  () => props.dictionaryId,
  (newId) => {
    if (newId) {
      fetchItemList()
    }
  },
  { immediate: true }
)
</script>

<style lang="scss" scoped>
.dictionary-config {
  .config-header {
    margin-bottom: 20px;
  }
}
</style>

