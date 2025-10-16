# Gunicorn 配置文件
import os

# 绑定地址和端口
bind = f"0.0.0.0:{os.getenv('PORT', '5000')}"

# Worker 进程数量
# 推荐公式: (2 x CPU核心数) + 1
workers = int(os.getenv('GUNICORN_WORKERS', '2'))

# Worker 类型
worker_class = 'sync'

# 每个 worker 的线程数
threads = int(os.getenv('GUNICORN_THREADS', '4'))

# Worker 超时时间（秒）
timeout = 120

# 保持连接时间（秒）
keepalive = 5

# 最大请求数，超过后worker会重启（防止内存泄漏）
max_requests = 1000
max_requests_jitter = 50

# 日志级别
loglevel = os.getenv('GUNICORN_LOG_LEVEL', 'info')

# 访问日志
accesslog = '-'  # 输出到 stdout
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s"'

# 错误日志
errorlog = '-'  # 输出到 stderr

# 预加载应用（提高性能）
preload_app = True

# Daemon 模式（Zeabur 中不需要）
daemon = False
