# 快速启动指南

本指南将帮助您快速启动字典管理系统。

## 前置要求

- Python 3.8+
- Node.js 16+
- npm 或 yarn

## 后端快速启动

### 1. 进入后端目录

```bash
cd backend/dictionary
```

### 2. 创建并激活虚拟环境（推荐）

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate
```

### 3. 安装依赖

```bash
pip install -r ../requirements.txt
```

### 4. 数据库迁移

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. 创建超级用户（可选）

```bash
python manage.py createsuperuser
```

### 6. 初始化示例数据（可选）

```bash
python manage.py init_dictionaries
```

这将创建图片中显示的8个示例字典。

### 7. 启动开发服务器

```bash
python manage.py runserver
```

后端服务将在 `http://127.0.0.1:8000` 启动。

### 8. 访问 API 文档

- Swagger UI: http://127.0.0.1:8000/swagger/
- ReDoc: http://127.0.0.1:8000/redoc/

## 前端快速启动

### 1. 进入前端目录

```bash
cd frontend
```

### 2. 安装依赖

```bash
npm install
# 或
yarn install
```

### 3. 启动开发服务器

```bash
npm run dev
# 或
yarn dev
```

前端服务将在 `http://localhost:5173` 启动。

## 访问系统

打开浏览器访问：http://localhost:5173

## 常见问题

### 1. 后端启动失败

**问题**: `ModuleNotFoundError: No module named 'rest_framework'`

**解决**: 确保已激活虚拟环境并安装了所有依赖：
```bash
source venv/bin/activate
pip install -r ../requirements.txt
```

### 2. 前端无法连接后端

**问题**: 前端请求失败，显示网络错误

**解决**: 
1. 确保后端服务正在运行（http://127.0.0.1:8000）
2. 检查 `vite.config.js` 中的代理配置
3. 检查浏览器控制台的错误信息

### 3. CORS 错误

**问题**: 浏览器控制台显示 CORS 错误

**解决**: 检查 `backend/dictionary/dictionary/settings.py` 中的 `CORS_ALLOWED_ORIGINS` 配置，确保包含 `http://localhost:5173`

### 4. 数据库迁移错误

**问题**: `django.db.utils.OperationalError`

**解决**: 
1. 确保数据库文件权限正确
2. 如果是 SQLite，确保目录可写
3. 尝试删除 `db.sqlite3` 后重新迁移

## 下一步

- 查看 [README.md](README.md) 了解完整功能
- 查看 [API_DOCUMENTATION.md](API_DOCUMENTATION.md) 了解 API 详情
- 查看 [DEPLOYMENT.md](DEPLOYMENT.md) 了解部署方法

## 测试 API

使用 curl 测试 API：

```bash
# 获取字典列表
curl http://127.0.0.1:8000/api/v1/dictionaries/

# 创建字典
curl -X POST http://127.0.0.1:8000/api/v1/dictionaries/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "测试字典",
    "code": "test_dict",
    "status": true,
    "sort_order": 1
  }'
```

## 开发提示

1. **热重载**: 前端使用 Vite，修改代码后自动刷新
2. **API 文档**: 使用 Swagger UI 测试 API 接口
3. **数据库管理**: 访问 http://127.0.0.1:8000/admin/ 使用 Django 管理后台
4. **调试模式**: 开发环境默认启用 DEBUG，生产环境请关闭

