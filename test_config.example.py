import os
from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

class TestConfig:
    """测试配置示例类"""
    # 服务器基础URL
    BASE_URL = os.getenv('BASE_URL', 'http://localhost:8080/api')
    
    # 默认请求头
    DEFAULT_HEADERS = {
        "Content-Type": os.getenv('DEFAULT_HEADERS_CONTENT_TYPE', 'application/json'),
        "Authorization": os.getenv('DEFAULT_HEADERS_AUTHORIZATION', 'Bearer your-token-here'),
        "User-Agent": os.getenv('DEFAULT_HEADERS_USER_AGENT', 'Swagger-API-Test/1.0')
    }
    
    # 请求超时时间（秒）
    TIMEOUT = int(os.getenv('TIMEOUT', '30'))