# 部署文档

本文档详细说明如何将字典管理系统部署到生产环境。

## 目录

- [环境要求](#环境要求)
- [后端部署](#后端部署)
- [前端部署](#前端部署)
- [Nginx 配置](#nginx-配置)
- [数据库配置](#数据库配置)
- [安全配置](#安全配置)
- [监控和维护](#监控和维护)

## 环境要求

### 服务器要求

- **操作系统**: Linux (Ubuntu 20.04+ / CentOS 7+)
- **Python**: 3.8+
- **Node.js**: 16+
- **数据库**: PostgreSQL 12+ / MySQL 8+ / SQLite（开发环境）
- **Web 服务器**: Nginx 1.18+

### 软件依赖

- Git
- pip
- npm / yarn
- Supervisor（进程管理）
- Gunicorn（WSGI 服务器）

## 后端部署

### 1. 准备服务器

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装 Python 和 pip
sudo apt install python3 python3-pip python3-venv -y

# 安装 PostgreSQL（可选，如果使用 PostgreSQL）
sudo apt install postgresql postgresql-contrib -y
```

### 2. 克隆项目

```bash
cd /var/www
git clone <your-repo-url> dictionary-admin
cd dictionary-admin/backend/dictionary
```

### 3. 创建虚拟环境

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. 安装依赖

```bash
pip install -r ../requirements.txt
pip install gunicorn  # 生产环境 WSGI 服务器
```

### 5. 配置环境变量

创建 `.env` 文件：

```bash
cd /var/www/dictionary-admin/backend/dictionary
nano .env
```

添加以下内容：

```env
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com,127.0.0.1
DATABASE_URL=postgresql://user:password@localhost:5432/dictionary_db
```

### 6. 更新 settings.py

修改 `dictionary/settings.py`：

```python
import os
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='').split(',')

# 数据库配置（PostgreSQL 示例）
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME', default='dictionary_db'),
        'USER': config('DB_USER', default='postgres'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST', default='localhost'),
        'PORT': config('DB_PORT', default='5432'),
    }
}

# 静态文件配置
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# 媒体文件配置
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

### 7. 数据库迁移

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py collectstatic
python manage.py createsuperuser
```

### 8. 配置 Gunicorn

创建 Gunicorn 配置文件 `gunicorn_config.py`：

```python
bind = "127.0.0.1:8000"
workers = 4
worker_class = "sync"
timeout = 120
keepalive = 5
max_requests = 1000
max_requests_jitter = 50
```

### 9. 使用 Supervisor 管理进程

安装 Supervisor：

```bash
sudo apt install supervisor -y
```

创建 Supervisor 配置文件 `/etc/supervisor/conf.d/dictionary-admin.conf`：

```ini
[program:dictionary-admin]
command=/var/www/dictionary-admin/backend/dictionary/venv/bin/gunicorn dictionary.wsgi:application -c /var/www/dictionary-admin/backend/dictionary/gunicorn_config.py
directory=/var/www/dictionary-admin/backend/dictionary
user=www-data
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/dictionary-admin/gunicorn.log
```

启动服务：

```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start dictionary-admin
```

## 前端部署

### 1. 安装 Node.js

```bash
# 使用 NodeSource 安装 Node.js 18
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs
```

### 2. 构建前端

```bash
cd /var/www/dictionary-admin/frontend
npm install
npm run build
```

构建完成后，`dist` 目录包含所有静态文件。

### 3. 配置环境变量

创建 `.env.production`：

```env
VITE_API_BASE_URL=https://api.your-domain.com
```

重新构建：

```bash
npm run build
```

## Nginx 配置

### 完整配置示例

创建 `/etc/nginx/sites-available/dictionary-admin`：

```nginx
# 上游服务器（后端）
upstream django {
    server 127.0.0.1:8000;
}

# HTTP 服务器
server {
    listen 80;
    server_name your-domain.com www.your-domain.com;
    
    # 重定向到 HTTPS
    return 301 https://$server_name$request_uri;
}

# HTTPS 服务器
server {
    listen 443 ssl http2;
    server_name your-domain.com www.your-domain.com;
    
    # SSL 证书配置
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    
    # 前端静态文件
    root /var/www/dictionary-admin/frontend/dist;
    index index.html;
    
    # 前端路由
    location / {
        try_files $uri $uri/ /index.html;
    }
    
    # API 代理
    location /api {
        proxy_pass http://django;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }
    
    # 静态文件
    location /static {
        alias /var/www/dictionary-admin/backend/dictionary/staticfiles;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    # 媒体文件
    location /media {
        alias /var/www/dictionary-admin/backend/dictionary/media;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    # 安全头
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    
    # 日志
    access_log /var/log/nginx/dictionary-admin-access.log;
    error_log /var/log/nginx/dictionary-admin-error.log;
}
```

### 启用配置

```bash
sudo ln -s /etc/nginx/sites-available/dictionary-admin /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### SSL 证书（Let's Encrypt）

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com -d www.your-domain.com
```

## 数据库配置

### PostgreSQL 配置

```bash
# 创建数据库和用户
sudo -u postgres psql

CREATE DATABASE dictionary_db;
CREATE USER dictionary_user WITH PASSWORD 'your_password';
ALTER ROLE dictionary_user SET client_encoding TO 'utf8';
ALTER ROLE dictionary_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE dictionary_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE dictionary_db TO dictionary_user;
\q
```

### MySQL 配置

```bash
sudo mysql -u root -p

CREATE DATABASE dictionary_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'dictionary_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON dictionary_db.* TO 'dictionary_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

## 安全配置

### 1. 防火墙配置

```bash
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
```

### 2. Django 安全设置

在 `settings.py` 中添加：

```python
# 安全设置
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
```

### 3. CORS 配置

在生产环境中，限制允许的源：

```python
CORS_ALLOWED_ORIGINS = [
    "https://your-domain.com",
    "https://www.your-domain.com",
]
```

## 监控和维护

### 1. 日志管理

- **Gunicorn 日志**: `/var/log/dictionary-admin/gunicorn.log`
- **Nginx 访问日志**: `/var/log/nginx/dictionary-admin-access.log`
- **Nginx 错误日志**: `/var/log/nginx/dictionary-admin-error.log`
- **Django 日志**: 配置 `settings.py` 中的 `LOGGING`

### 2. 定期备份

创建备份脚本 `/usr/local/bin/backup-dictionary.sh`：

```bash
#!/bin/bash
BACKUP_DIR="/var/backups/dictionary-admin"
DATE=$(date +%Y%m%d_%H%M%S)

# 备份数据库
pg_dump -U dictionary_user dictionary_db > $BACKUP_DIR/db_$DATE.sql

# 备份媒体文件
tar -czf $BACKUP_DIR/media_$DATE.tar.gz /var/www/dictionary-admin/backend/dictionary/media

# 删除 30 天前的备份
find $BACKUP_DIR -type f -mtime +30 -delete
```

添加到 crontab：

```bash
0 2 * * * /usr/local/bin/backup-dictionary.sh
```

### 3. 性能优化

- 使用 Redis 缓存（可选）
- 配置数据库连接池
- 启用 Gzip 压缩
- 使用 CDN 加速静态资源

### 4. 更新部署

```bash
# 拉取最新代码
cd /var/www/dictionary-admin
git pull

# 更新后端
cd backend/dictionary
source venv/bin/activate
pip install -r ../requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo supervisorctl restart dictionary-admin

# 更新前端
cd ../../frontend
npm install
npm run build
sudo systemctl reload nginx
```

## 故障排查

### 常见问题

1. **502 Bad Gateway**
   - 检查 Gunicorn 是否运行：`sudo supervisorctl status`
   - 检查端口是否被占用：`netstat -tlnp | grep 8000`

2. **静态文件 404**
   - 运行 `python manage.py collectstatic`
   - 检查 Nginx 配置中的静态文件路径

3. **数据库连接错误**
   - 检查数据库服务是否运行
   - 验证数据库用户权限
   - 检查防火墙设置

4. **CORS 错误**
   - 检查 `CORS_ALLOWED_ORIGINS` 配置
   - 验证请求头设置

## 性能调优

### Gunicorn 优化

根据服务器 CPU 核心数调整 workers：

```python
# gunicorn_config.py
import multiprocessing
workers = multiprocessing.cpu_count() * 2 + 1
```

### 数据库优化

- 添加适当的索引
- 定期执行 `VACUUM` 和 `ANALYZE`（PostgreSQL）
- 配置连接池

## 总结

完成以上步骤后，你的字典管理系统应该已经成功部署到生产环境。定期检查日志、备份数据，并保持系统和依赖的更新。

