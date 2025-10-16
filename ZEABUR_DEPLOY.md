# Zeabur 部署指南

本文档详细说明如何将"历史记忆殿堂"项目部署到 Zeabur 平台。

## 前置准备

### 1. 注册 Zeabur 账号

访问 [Zeabur](https://zeabur.com) 并注册账号。

### 2. 准备 Git 仓库

将项目代码推送到 GitHub、GitLab 或其他 Git 托管平台。

```bash
# 初始化 Git 仓库（如果还没有）
git init

# 添加所有文件
git add .

# 提交
git commit -m "Prepare for Zeabur deployment"

# 添加远程仓库（替换为您的仓库地址）
git remote add origin https://github.com/your-username/your-repo.git

# 推送到远程
git push -u origin main
```

## 项目配置说明

### 文件结构

确保项目包含以下文件：

```
war/
├── app.py                    # ✅ Flask 主应用（支持 PORT 环境变量）
├── requirements.txt          # ✅ Python 依赖（包含 gunicorn）
├── gunicorn.conf.py         # ✅ Gunicorn 配置文件
├── templates/               # ✅ HTML 模板
├── static/                  # ✅ 静态文件（CSS, 图片）
└── .gitignore              # ✅ Git 忽略文件
```

### 关键配置

#### 1. app.py 已配置环境变量支持

```python
if __name__ == '__main__':
    # 支持 Zeabur 和本地开发环境
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV') != 'production'
    app.run(debug=debug, host='0.0.0.0', port=port)
```

#### 2. requirements.txt 包含必要依赖

```
Flask==3.0.0
Werkzeug==3.0.1
gunicorn==21.2.0
```

#### 3. Gunicorn 配置文件

项目已包含 `gunicorn.conf.py`，Zeabur 会自动使用 Gunicorn 作为生产服务器。

## 部署步骤

### 方法一：通过 Zeabur Dashboard 部署（推荐）

#### 1. 登录 Zeabur

访问 [Zeabur Dashboard](https://dash.zeabur.com)

#### 2. 创建新项目

- 点击 **"Create Project"** 或 **"新建项目"**
- 输入项目名称（如：historical-memory-hall）
- 选择区域（推荐选择离您最近的区域）

#### 3. 部署服务

- 在项目页面，点击 **"Deploy Service"** 或 **"Add New Service"**
- 选择 **"Deploy your source code"** 或 **"部署你的源代码"**
- 选择您的 Git 仓库（GitHub/GitLab）
- 搜索并选择您的仓库
- 点击 **"Import"** 或 **"导入"**

#### 4. 配置环境变量（可选）

在服务设置中添加环境变量：

- `FLASK_ENV=production` - 设置为生产环境
- `GUNICORN_WORKERS=2` - Worker 进程数
- `GUNICORN_THREADS=4` - 每个 Worker 的线程数

#### 5. 等待部署完成

- Zeabur 会自动检测 Flask 项目
- 自动安装依赖（从 requirements.txt）
- 自动使用 Gunicorn 启动应用
- 部署通常需要 2-5 分钟

#### 6. 访问应用

部署完成后，Zeabur 会提供一个域名，如：
- `https://your-app.zeabur.app`

您也可以绑定自定义域名。

### 方法二：使用 Zeabur CLI 部署

#### 1. 安装 Zeabur CLI

```bash
# macOS/Linux
curl -fsSL https://cli.zeabur.com/install.sh | bash

# Windows (PowerShell)
iwr https://cli.zeabur.com/install.ps1 | iex
```

#### 2. 登录

```bash
zeabur auth login
```

#### 3. 部署

```bash
cd war  # 进入项目目录
zeabur deploy
```

## 常见问题

### 1. 端口配置

**问题**: 应用无法启动，提示端口错误

**解决方案**:
- 确保 `app.py` 使用 `os.getenv('PORT', 5000)` 读取端口
- Zeabur 会自动设置 `PORT` 环境变量

### 2. 静态文件 404

**问题**: CSS 和图片无法加载

**解决方案**:
- 确保静态文件在 `static/` 目录下
- 检查 HTML 中使用 `url_for('static', filename='...')`
- Zeabur 会自动处理 Flask 静态文件路由

### 3. 依赖安装失败

**问题**: 部署时依赖安装失败

**解决方案**:
- 确保 `requirements.txt` 格式正确
- 版本号使用 `==` 精确指定
- 避免使用本地或私有包

### 4. 内存不足

**问题**: 应用频繁重启或崩溃

**解决方案**:
- 在 Zeabur Dashboard 中升级服务计划
- 减少 `GUNICORN_WORKERS` 数量
- 优化应用代码，减少内存使用

### 5. 部署超时

**问题**: 部署过程卡住或超时

**解决方案**:
- 检查网络连接
- 重新触发部署
- 联系 Zeabur 支持

## 性能优化建议

### 1. 启用 CDN

在 Zeabur 中为静态文件启用 CDN 加速：
- 图片文件
- CSS/JS 文件

### 2. 配置缓存

在 HTML 中设置合适的缓存头：

```python
@app.after_request
def add_header(response):
    if request.path.startswith('/static/'):
        response.cache_control.max_age = 86400  # 1 天
    return response
```

### 3. 压缩响应

```python
from flask_compress import Compress
Compress(app)
```

别忘了在 requirements.txt 中添加 `flask-compress`。

### 4. 调整 Worker 配置

根据实际负载调整 Gunicorn 配置：
- 低流量: `GUNICORN_WORKERS=1, GUNICORN_THREADS=2`
- 中流量: `GUNICORN_WORKERS=2, GUNICORN_THREADS=4`（默认）
- 高流量: `GUNICORN_WORKERS=4, GUNICORN_THREADS=4`

## 监控和日志

### 查看日志

在 Zeabur Dashboard 中：
1. 选择您的服务
2. 点击 "Logs" 标签页
3. 实时查看应用日志

### 监控指标

Zeabur 提供以下监控指标：
- CPU 使用率
- 内存使用率
- 请求数量
- 响应时间

## 更新部署

### 自动部署

Zeabur 支持自动部署：
- 推送代码到 Git 仓库
- Zeabur 自动检测并重新部署

### 手动部署

在 Zeabur Dashboard 中：
1. 选择您的服务
2. 点击 "Redeploy" 按钮
3. 选择要部署的分支/提交

## 回滚

如果新版本出现问题：
1. 在 Zeabur Dashboard 中查看部署历史
2. 选择之前的稳定版本
3. 点击 "Redeploy" 回滚

## 自定义域名

### 1. 在 Zeabur 中添加域名

- 进入服务设置
- 点击 "Domains"
- 添加您的自定义域名

### 2. 配置 DNS

在您的域名提供商处添加 CNAME 记录：
```
your-domain.com  →  your-app.zeabur.app
```

### 3. 启用 HTTPS

Zeabur 自动为所有域名提供免费的 SSL 证书（Let's Encrypt）。

## 环境变量管理

### 设置环境变量

在 Zeabur Dashboard 中：
1. 选择您的服务
2. 点击 "Environment Variables"
3. 添加变量：
   - `FLASK_ENV=production`
   - `SECRET_KEY=your-secret-key`
   - 其他自定义变量

### 重要提示

- 不要在代码中硬编码密钥
- 使用环境变量存储敏感信息
- `.env` 文件不要提交到 Git

## 成本估算

Zeabur 提供免费套餐和付费套餐：

- **免费套餐**: 适合个人项目和测试
  - 一定的计算资源
  - 公共域名
  - 基础功能

- **付费套餐**: 适合生产环境
  - 更多计算资源
  - 自定义域名
  - 更好的性能和可靠性

访问 [Zeabur 定价页面](https://zeabur.com/pricing) 查看详细信息。

## 技术支持

如需帮助：
- **Zeabur 文档**: https://zeabur.com/docs
- **Zeabur Discord**: https://discord.gg/zeabur
- **GitHub Issues**: https://github.com/zeabur/zeabur

## 部署检查清单

在部署前确认：

- [ ] Git 仓库已创建并推送代码
- [ ] `app.py` 支持 PORT 环境变量
- [ ] `requirements.txt` 包含所有依赖
- [ ] `gunicorn.conf.py` 配置正确
- [ ] `.gitignore` 已配置
- [ ] 静态文件路径正确
- [ ] 图片已放置在 `static/images/` 目录
- [ ] 已注册 Zeabur 账号
- [ ] 已连接 Git 账号到 Zeabur

---

**祝您部署顺利！**

如有问题，请参考 [Zeabur 官方文档](https://zeabur.com/docs/zh-CN/guides/python/flask) 或联系技术支持。
