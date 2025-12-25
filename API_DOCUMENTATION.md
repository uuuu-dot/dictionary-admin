# API 文档

本文档详细说明了字典管理系统的所有 API 接口。

## 基础信息

- **Base URL**: `http://127.0.0.1:8000/api/v1/`
- **认证方式**: Session Authentication / Basic Authentication
- **数据格式**: JSON
- **字符编码**: UTF-8

## 通用响应格式

### 成功响应

```json
{
  "count": 100,
  "next": "http://127.0.0.1:8000/api/v1/dictionaries/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "字典名称",
      "code": "dict_code",
      ...
    }
  ]
}
```

### 错误响应

```json
{
  "detail": "错误信息",
  "field_name": ["字段错误信息"]
}
```

## 字典管理接口

### 1. 获取字典列表

**请求**
```
GET /api/v1/dictionaries/
```

**查询参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | Integer | 否 | 页码，默认 1 |
| page_size | Integer | 否 | 每页数量，默认 20 |
| search | String | 否 | 关键词搜索（名称、编号、描述） |
| name | String | 否 | 字典名称（模糊搜索） |
| code | String | 否 | 字典编号（模糊搜索） |
| status | Boolean | 否 | 状态过滤（true/false） |
| ordering | String | 否 | 排序字段（如：`sort_order`, `-created_at`） |

**响应示例**
```json
{
  "count": 8,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "启用/禁用-布尔值",
      "code": "button_status_bool",
      "status": true,
      "sort_order": 1,
      "description": "",
      "items_count": 2,
      "created_at": "2024-01-01 10:00:00",
      "updated_at": "2024-01-01 10:00:00"
    }
  ]
}
```

### 2. 获取字典详情

**请求**
```
GET /api/v1/dictionaries/{id}/
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典ID |

**响应示例**
```json
{
  "id": 1,
  "name": "启用/禁用-布尔值",
  "code": "button_status_bool",
  "status": true,
  "sort_order": 1,
  "description": "",
  "items_count": 2,
  "items": [
    {
      "id": 1,
      "label": "启用",
      "value": "true",
      "status": true,
      "sort_order": 1,
      "extra_data": {},
      "created_at": "2024-01-01 10:00:00",
      "updated_at": "2024-01-01 10:00:00"
    },
    {
      "id": 2,
      "label": "禁用",
      "value": "false",
      "status": true,
      "sort_order": 2,
      "extra_data": {},
      "created_at": "2024-01-01 10:00:00",
      "updated_at": "2024-01-01 10:00:00"
    }
  ],
  "created_at": "2024-01-01 10:00:00",
  "updated_at": "2024-01-01 10:00:00"
}
```

### 3. 创建字典

**请求**
```
POST /api/v1/dictionaries/
Content-Type: application/json
```

**请求体**

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| name | String | 是 | 字典名称 |
| code | String | 是 | 字典编号（唯一，小写字母、数字、下划线） |
| status | Boolean | 否 | 状态，默认 true |
| sort_order | Integer | 否 | 排序，默认 0 |
| description | String | 否 | 描述 |

**请求示例**
```json
{
  "name": "用户类型",
  "code": "user_type",
  "status": true,
  "sort_order": 1,
  "description": "用户类型字典"
}
```

**响应示例**
```json
{
  "id": 9,
  "name": "用户类型",
  "code": "user_type",
  "status": true,
  "sort_order": 1,
  "description": "用户类型字典",
  "items_count": 0,
  "created_at": "2024-01-01 10:00:00",
  "updated_at": "2024-01-01 10:00:00"
}
```

### 4. 更新字典

**请求**
```
PUT /api/v1/dictionaries/{id}/
Content-Type: application/json
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典ID |

**请求体**（同创建字典，所有字段必填）

**响应示例**（同创建字典）

### 5. 部分更新字典

**请求**
```
PATCH /api/v1/dictionaries/{id}/
Content-Type: application/json
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典ID |

**请求体**（只需包含要更新的字段）

**请求示例**
```json
{
  "status": false
}
```

**响应示例**（同创建字典）

### 6. 删除字典

**请求**
```
DELETE /api/v1/dictionaries/{id}/
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典ID |

**响应**
```
HTTP 204 No Content
```

### 7. 切换字典状态

**请求**
```
POST /api/v1/dictionaries/{id}/toggle_status/
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典ID |

**响应示例**
```json
{
  "id": 1,
  "name": "启用/禁用-布尔值",
  "code": "button_status_bool",
  "status": false,
  ...
}
```

## 字典项管理接口

### 1. 获取字典项列表

**请求**
```
GET /api/v1/dictionary-items/
```

**查询参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | Integer | 否 | 页码 |
| page_size | Integer | 否 | 每页数量 |
| dictionary_id | Integer | 否 | 字典ID（过滤特定字典的字典项） |
| search | String | 否 | 关键词搜索（标签、值） |
| ordering | String | 否 | 排序字段 |

**响应示例**
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "label": "启用",
      "value": "true",
      "status": true,
      "sort_order": 1,
      "extra_data": {},
      "created_at": "2024-01-01 10:00:00",
      "updated_at": "2024-01-01 10:00:00"
    }
  ]
}
```

### 2. 获取字典项详情

**请求**
```
GET /api/v1/dictionary-items/{id}/
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典项ID |

**响应示例**
```json
{
  "id": 1,
  "label": "启用",
  "value": "true",
  "status": true,
  "sort_order": 1,
  "extra_data": {},
  "created_at": "2024-01-01 10:00:00",
  "updated_at": "2024-01-01 10:00:00"
}
```

### 3. 创建字典项

**请求**
```
POST /api/v1/dictionary-items/
Content-Type: application/json
```

**请求体**

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| dictionary | Integer | 是 | 字典ID |
| label | String | 是 | 标签（显示名称） |
| value | String | 是 | 值（程序使用，同一字典下唯一） |
| status | Boolean | 否 | 状态，默认 true |
| sort_order | Integer | 否 | 排序，默认 0 |
| extra_data | Object | 否 | 扩展数据（JSON对象） |

**请求示例**
```json
{
  "dictionary": 1,
  "label": "启用",
  "value": "true",
  "status": true,
  "sort_order": 1,
  "extra_data": {}
}
```

**响应示例**
```json
{
  "id": 1,
  "label": "启用",
  "value": "true",
  "status": true,
  "sort_order": 1,
  "extra_data": {},
  "created_at": "2024-01-01 10:00:00",
  "updated_at": "2024-01-01 10:00:00"
}
```

### 4. 更新字典项

**请求**
```
PUT /api/v1/dictionary-items/{id}/
Content-Type: application/json
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典项ID |

**请求体**（同创建字典项，所有字段必填）

**响应示例**（同创建字典项）

### 5. 部分更新字典项

**请求**
```
PATCH /api/v1/dictionary-items/{id}/
Content-Type: application/json
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典项ID |

**请求体**（只需包含要更新的字段）

**请求示例**
```json
{
  "status": false
}
```

**响应示例**（同创建字典项）

### 6. 删除字典项

**请求**
```
DELETE /api/v1/dictionary-items/{id}/
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典项ID |

**响应**
```
HTTP 204 No Content
```

### 7. 切换字典项状态

**请求**
```
POST /api/v1/dictionary-items/{id}/toggle_status/
```

**路径参数**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | Integer | 是 | 字典项ID |

**响应示例**
```json
{
  "id": 1,
  "label": "启用",
  "value": "true",
  "status": false,
  ...
}
```

## 错误码说明

| HTTP 状态码 | 说明 |
|------------|------|
| 200 | 请求成功 |
| 201 | 创建成功 |
| 204 | 删除成功（无响应体） |
| 400 | 请求参数错误 |
| 401 | 未授权，需要认证 |
| 403 | 拒绝访问 |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |

## 数据验证规则

### 字典编号（code）验证

- 只能包含小写字母、数字和下划线
- 必须以字母开头
- 长度限制：1-50 个字符
- 必须唯一

**示例**
- ✅ `user_type`
- ✅ `button_status_bool`
- ✅ `config_form_type`
- ❌ `UserType`（包含大写字母）
- ❌ `123dict`（以数字开头）
- ❌ `user-type`（包含连字符）

### 字典项值（value）验证

- 同一字典下的值必须唯一
- 长度限制：1-100 个字符

## 使用示例

### Python 示例

```python
import requests

# 获取字典列表
response = requests.get('http://127.0.0.1:8000/api/v1/dictionaries/')
data = response.json()
print(data)

# 创建字典
new_dict = {
    "name": "测试字典",
    "code": "test_dict",
    "status": True,
    "sort_order": 1
}
response = requests.post(
    'http://127.0.0.1:8000/api/v1/dictionaries/',
    json=new_dict
)
print(response.json())
```

### JavaScript 示例

```javascript
// 获取字典列表
fetch('http://127.0.0.1:8000/api/v1/dictionaries/')
  .then(response => response.json())
  .then(data => console.log(data));

// 创建字典
fetch('http://127.0.0.1:8000/api/v1/dictionaries/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    name: '测试字典',
    code: 'test_dict',
    status: true,
    sort_order: 1
  })
})
  .then(response => response.json())
  .then(data => console.log(data));
```

## 更多信息

访问 Swagger UI 查看交互式 API 文档：
- http://127.0.0.1:8000/swagger/

