# 字典管理系统

一个基于 Django REST Framework 和 Vue3 的现代化字典管理系统，提供完整的字典和字典项管理功能。

## 项目特性

- ✅ **规范的后端架构**：使用 Django REST Framework 构建 RESTful API
- ✅ **现代化的前端**：基于 Vue3 + Element Plus 构建响应式界面
- ✅ **完整的 CRUD 操作**：支持字典和字典项的增删改查
- ✅ **灵活的搜索和过滤**：支持多条件搜索和状态过滤
- ✅ **状态管理**：支持字典和字典项的启用/禁用切换
- ✅ **排序功能**：支持自定义排序
- ✅ **API 文档**：集成 Swagger/ReDoc 自动生成 API 文档
- ✅ **CORS 支持**：配置跨域资源共享
- ✅ **代码规范**：遵循 Django 和 Vue 最佳实践

## 项目结构

```
dictionary-admin/
├── backend/                 # 后端项目
│   └── dictionary/         # Django 项目目录
│       ├── dictionary/     # 项目配置
│       │   ├── settings.py # Django 配置
│       │   └── urls.py     # 路由配置
│       ├── dictionaries/   # 字典管理应用
│       │   ├── models.py   # 数据模型
│       │   ├── serializers.py # 序列化器
│       │   ├── views.py    # 视图集
│       │   ├── filters.py  # 过滤器
│       │   └── urls.py     # 应用路由
│       └── manage.py       # Django 管理脚本
├── frontend/               # 前端项目
│   ├── src/
│   │   ├── api/           # API 接口
│   │   ├── components/   # 组件
│   │   ├── layouts/       # 布局组件
│   │   ├── router/        # 路由配置
│   │   ├── styles/        # 样式文件
│   │   ├── utils/         # 工具函数
│   │   └── views/         # 页面组件
│   ├── package.json
│   └── vite.config.js
└── README.md              # 项目说明文档
```

## 技术栈

### 后端
- **Django 5.2**：Web 框架
- **Django REST Framework 3.15**：RESTful API 框架
- **django-cors-headers**：CORS 支持
- **django-filter**：过滤功能
- **drf-yasg**：API 文档生成

### 前端
- **Vue 3.4**：渐进式 JavaScript 框架
- **Vue Router 4**：路由管理
- **Pinia 2**：状态管理
- **Element Plus 2.5**：UI 组件库
- **Axios 1.6**：HTTP 客户端
- **Vite 5**：构建工具

## 快速开始

### 环境要求

- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 后端设置

1. **进入后端目录**
```bash
cd backend/dictionary
```

2. **创建虚拟环境（推荐）**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **安装依赖**
```bash
pip install -r ../requirements.txt
```

4. **数据库迁移**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **创建超级用户（可选）**
```bash
python manage.py createsuperuser
```

6. **运行开发服务器**
```bash
python manage.py runserver
```

后端服务将在 `http://127.0.0.1:8000` 启动

### 前端设置

1. **进入前端目录**
```bash
cd frontend
```

2. **安装依赖**
```bash
npm install
# 或
yarn install
```

3. **配置环境变量**
```bash
cp .env.example .env
# 编辑 .env 文件，设置 API 基础 URL
```

4. **运行开发服务器**
```bash
npm run dev
# 或
yarn dev
```

前端服务将在 `http://localhost:5173` 启动

## API 文档

启动后端服务后，可以访问以下地址查看 API 文档：

- **Swagger UI**: http://127.0.0.1:8000/swagger/
- **ReDoc**: http://127.0.0.1:8000/redoc/
- **JSON Schema**: http://127.0.0.1:8000/swagger.json

## 主要功能

### 字典管理

- ✅ 字典列表展示（支持分页）
- ✅ 字典搜索（按名称、编号、关键词）
- ✅ 字典过滤（按状态）
- ✅ 添加字典
- ✅ 编辑字典
- ✅ 删除字典
- ✅ 切换字典状态
- ✅ 字典排序

### 字典项管理

- ✅ 字典项列表展示
- ✅ 添加字典项
- ✅ 编辑字典项
- ✅ 删除字典项
- ✅ 切换字典项状态
- ✅ 字典项排序

## API 接口说明

### 字典接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/dictionaries/` | 获取字典列表 |
| POST | `/api/v1/dictionaries/` | 创建字典 |
| GET | `/api/v1/dictionaries/{id}/` | 获取字典详情 |
| PUT | `/api/v1/dictionaries/{id}/` | 更新字典 |
| PATCH | `/api/v1/dictionaries/{id}/` | 部分更新字典 |
| DELETE | `/api/v1/dictionaries/{id}/` | 删除字典 |
| POST | `/api/v1/dictionaries/{id}/toggle_status/` | 切换字典状态 |

### 字典项接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/dictionary-items/` | 获取字典项列表 |
| POST | `/api/v1/dictionary-items/` | 创建字典项 |
| GET | `/api/v1/dictionary-items/{id}/` | 获取字典项详情 |
| PUT | `/api/v1/dictionary-items/{id}/` | 更新字典项 |
| PATCH | `/api/v1/dictionary-items/{id}/` | 部分更新字典项 |
| DELETE | `/api/v1/dictionary-items/{id}/` | 删除字典项 |
| POST | `/api/v1/dictionary-items/{id}/toggle_status/` | 切换字典项状态 |

### 查询参数

#### 字典列表查询参数

- `page`: 页码（默认：1）
- `page_size`: 每页数量（默认：20）
- `search`: 关键词搜索（搜索名称、编号、描述）
- `name`: 字典名称（模糊搜索）
- `code`: 字典编号（模糊搜索）
- `status`: 状态（true/false）
- `ordering`: 排序字段（如：`sort_order`, `-created_at`）

#### 字典项列表查询参数

- `page`: 页码
- `page_size`: 每页数量
- `dictionary_id`: 字典ID（过滤特定字典的字典项）
- `search`: 关键词搜索（搜索标签、值）
- `ordering`: 排序字段

## 数据模型

### Dictionary（字典）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| name | String(100) | 字典名称 |
| code | String(50) | 字典编号（唯一） |
| status | Boolean | 状态（启用/禁用） |
| sort_order | Integer | 排序 |
| description | Text | 描述 |
| created_at | DateTime | 创建时间 |
| updated_at | DateTime | 更新时间 |

### DictionaryItem（字典项）

| 字段 | 类型 | 说明 |
|------|------|------|
| id | Integer | 主键 |
| dictionary | ForeignKey | 所属字典 |
| label | String(100) | 标签（显示名称） |
| value | String(100) | 值（程序使用） |
| status | Boolean | 状态（启用/禁用） |
| sort_order | Integer | 排序 |
| extra_data | JSON | 扩展数据 |
| created_at | DateTime | 创建时间 |
| updated_at | DateTime | 更新时间 |

## 开发指南

### 后端开发

1. **添加新的模型字段**
   - 修改 `dictionaries/models.py`
   - 运行 `python manage.py makemigrations`
   - 运行 `python manage.py migrate`

2. **添加新的 API 接口**
   - 在 `dictionaries/views.py` 中添加视图
   - 在 `dictionaries/serializers.py` 中添加序列化器
   - 在 `dictionaries/urls.py` 中注册路由

3. **运行测试**
```bash
python manage.py test dictionaries
```

### 前端开发

1. **添加新页面**
   - 在 `src/views/` 中创建组件
   - 在 `src/router/index.js` 中添加路由

2. **添加新 API 接口**
   - 在 `src/api/` 中创建或修改 API 文件

3. **代码格式化**
```bash
npm run lint
```

## 部署说明

### 后端部署

1. **生产环境配置**
   - 修改 `settings.py` 中的 `DEBUG = False`
   - 配置 `ALLOWED_HOSTS`
   - 配置数据库（推荐 PostgreSQL 或 MySQL）
   - 配置静态文件服务

2. **使用 Gunicorn 运行**
```bash
pip install gunicorn
gunicorn dictionary.wsgi:application --bind 0.0.0.0:8000
```

3. **使用 Nginx 反向代理**
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /path/to/static/;
    }
}
```

### 前端部署

1. **构建生产版本**
```bash
npm run build
```

2. **部署到 Nginx**
```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /path/to/frontend/dist;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://127.0.0.1:8000;
    }
}
```

## 常见问题

### 1. CORS 错误

如果遇到 CORS 错误，检查 `settings.py` 中的 `CORS_ALLOWED_ORIGINS` 配置，确保包含前端地址。

### 2. 数据库迁移错误

如果迁移失败，可以尝试：
```bash
python manage.py migrate --run-syncdb
```

### 3. 前端无法连接后端

检查：
- 后端服务是否正常运行
- `vite.config.js` 中的代理配置
- `.env` 文件中的 API 地址配置

## 贡献指南

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

本项目采用 MIT 许可证。

## 联系方式

如有问题或建议，请提交 Issue 或 Pull Request。

---

**❤️ Powered by Django-Vue3-Admin Copyright © DVAdmin团队 ❤️**

