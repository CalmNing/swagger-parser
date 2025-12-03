# 用户指南

本文档提供了 swagger-parser 的详细使用指南，包括基本用法、高级功能和最佳实践。

## 📋 目录

- [快速开始](#快速开始)
- [基本用法](#基本用法)
- [配置管理](#配置管理)
- [模板引擎](#模板引擎)
- [性能优化](#性能优化)
- [错误处理](#错误处理)
- [插件系统](#插件系统)
- [Docker 部署](#docker-部署)
- [故障排除](#故障排除)
- [最佳实践](#最佳实践)

## 🚀 快速开始

### 安装

```bash
# 基本安装
pip install swagger-parser

# 完整安装（包含所有模板引擎）
pip install swagger-parser[templates]

# 开发版本安装
pip install -e .[dev,templates]
```

### 第一个示例

```python
from swagger_parser import Generator

# 创建生成器实例
generator = Generator()

# 生成 Pydantic 模型
result = generator.generate_models('api.json', 'models.py')
print(f"生成成功: {result.success}")

# 生成测试用例
result = generator.generate_tests('api.json', 'tests/')
print(f"生成文件数: {len(result.files_generated)}")

# 同时生成模型和测试
result = generator.generate_all('api.json', 'output/')
```

## 🔧 基本用法

### 命令行使用

```bash
# 显示帮助信息
swagger-parser --help

# 生成模型
swagger-parser generate models api.json -o output/

# 生成测试
swagger-parser generate tests api.json -o output/

# 生成所有内容
swagger-parser generate all api.json

# 验证规范文件
swagger-parser validate api.json
```

### 程序化使用

```python
from swagger_parser import Generator
from swagger_parser.core.models import GenerationConfig

# 使用生成器类
generator = Generator()

# 方法1: 直接调用方法
result = generator.generate_models('swagger.json', 'models.py')
result = generator.generate_tests('swagger.json', 'tests/')
result = generator.generate_all('swagger.json', 'output/')

# 方法2: 使用配置对象
config = GenerationConfig(
    input_source='swagger.json',
    output_dir='output/',
    target='both',
    models_output_file='models/schema_models.py',
    tests_output_dir='testcase',
    base_url='https://api.example.com',
    timeout=30
)

from swagger_parser.core import Parser
parser = Parser()
result = parser.parse_and_generate(config)
```

## ⚙️ 配置管理

### 环境变量配置

```bash
# .env 文件
SWAGGER_API_BASE_URL=https://api.example.com
SWAGGER_API_TIMEOUT=30
SWAGGER_TEMPLATE_ENGINE=mustache
SWAGGER_LOG_LEVEL=INFO
SWAGGER_CACHE_DIR=.cache
SWAGGER_MAX_CONCURRENT=4
```

### 程序化配置

```python
from swagger_parser.config import AppConfig

config = AppConfig(
    api={
        'base_url': 'https://api.example.com',
        'timeout': 30
    },
    template={
        'engine': 'jinja2',
        'template_dir': 'custom_templates/'
    },
    logging={
        'level': 'DEBUG',
        'format': 'json'
    },
    cache={
        'enabled': True,
        'ttl': 3600,
        'memory_capacity': 100
    }
)
```

### 配置文件

```yaml
# swagger-config.yaml
api:
  base_url: https://api.example.com
  timeout: 30

template:
  engine: jinja2
  template_dir: templates/

logging:
  level: INFO
  format: json

cache:
  enabled: true
  ttl: 3600
  strategy: lru
  capacity: 100
```

## 🎨 模板引擎

### 支持的模板引擎

项目支持多种模板引擎：

- **Mustache** (默认): 简单易用的逻辑无关模板
- **Jinja2**: 功能强大的模板引擎
- **Django**: Django 模板系统

### 切换模板引擎

```python
from swagger_parser.config import AppConfig

# 使用 Jinja2
config = AppConfig(template={'engine': 'jinja2'})

# 使用 Django 模板
config = AppConfig(template={'engine': 'django'})
```

### 自定义模板

创建自定义模板：

```jinja2
{# templates/model_template.jinja2 #}
{% for class_def in classes %}
from pydantic import BaseModel
{% if class_def.imports %}
from typing import {{ class_def.imports | join(', ') }}
{% endif %}

class {{ class_def.name }}(BaseModel):
    {% for field in class_def.fields %}
    {{ field.name }}: {{ field.type }}
    {% endfor %}
{% endfor %}
```

## ⚡ 性能优化

### 缓存策略

```python
from swagger_parser.utils.cache import Cache

# 文件缓存
cache = Cache(cache_dir='.cache', ttl=3600)

# LRU 内存缓存
from swagger_parser.utils.cache import LRUCache
memory_cache = LRUCache(capacity=100)

# LFU 内存缓存
from swagger_parser.utils.cache import LFUCache
lfu_cache = LFUCache(capacity=100)
```

### 异步处理

```python
import asyncio
from swagger_parser.asyncio import async_generate

async def generate_async():
    result = await async_generate('swagger.json', config)
    return result

# 运行异步生成
result = asyncio.run(generate_async())
```

### 性能监控

```python
from swagger_parser.logging import performance_monitor

with performance_monitor.monitor("parsing"):
    spec = parser.parse('swagger.json')

# 获取性能统计
metrics = performance_monitor.get_metrics_summary()
print(f"总执行时间: {metrics['total_duration']:.2f}s")
```

## 🚨 错误处理

### 异常类型

项目定义了多种异常类型：

- `SwaggerParseError`: 解析错误
- `GenerationError`: 生成错误
- `ValidationError`: 验证错误
- `ConfigurationError`: 配置错误
- `TemplateError`: 模板错误
- `NetworkError`: 网络错误

### 重试机制

```python
from swagger_parser.exceptions import retry, retry_network

@retry(max_attempts=3, delay=1.0)
def parse_with_retry(source: str):
    return parser.parse(source)

# 网络重试
@retry_network
def fetch_spec(url: str):
    return requests.get(url).json()
```

### 熔断器模式

```python
from swagger_parser.exceptions import CircuitBreaker

circuit_breaker = CircuitBreaker(
    failure_threshold=5,
    recovery_timeout=60.0
)

@circuit_breaker
def risky_operation():
    # 可能失败的操作
    pass
```

## 🔌 插件系统

### 创建自定义解析器

```python
from swagger_parser.core.interfaces import ParserStrategy
from swagger_parser.plugins import plugin_registry

class YAMLParser(ParserStrategy):
    def parse(self, source: str) -> Dict[str, Any]:
        import yaml
        with open(source, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def validate(self, spec: Dict[str, Any]) -> bool:
        return 'openapi' in spec

# 注册插件
plugin_registry.register_parser('yaml', YAMLParser)
```

### 创建自定义生成器

```python
from swagger_parser.core.interfaces import GeneratorStrategy

class TypeScriptGenerator(GeneratorStrategy):
    def generate(self, spec: Dict[str, Any], config) -> str:
        # 生成 TypeScript 接口
        return self._generate_typescript(spec)

    def get_output_path(self, config):
        return config.output_dir / 'types.ts'
```

## 🐳 Docker 部署

### 使用 Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  swagger-parser:
    image: swagger-parser:latest
    volumes:
      - ./specs:/app/specs:ro
      - ./output:/app/output
    command: ["generate", "all", "/app/specs/api.json", "/app/output"]
```

### 构建自定义镜像

```dockerfile
FROM swagger-parser:latest

# 添加自定义模板
COPY custom_templates/ /app/templates/

# 设置环境变量
ENV SWAGGER_TEMPLATE_ENGINE=jinja2
ENV SWAGGER_LOG_LEVEL=DEBUG

# 运行自定义命令
CMD ["generate", "all", "/app/api.json"]
```

## 🔧 故障排除

### 常见问题

#### 1. 模板渲染失败

**问题**: `TemplateError: template not found`

**解决方案**:
```bash
# 检查模板文件是否存在
ls templates/

# 确保模板引擎正确安装
pip install swagger-parser[templates]
```

#### 2. 解析 OpenAPI 规范失败

**问题**: `SwaggerParseError: invalid format`

**解决方案**:
```python
# 验证规范格式
from swagger_parser.core import Parser
parser = Parser()
try:
    spec = parser.parse('api.json')
    print("规范有效")
except Exception as e:
    print(f"规范无效: {e}")
```

#### 3. 内存不足

**问题**: 大型规范文件导致内存不足

**解决方案**:
```python
# 启用流式处理
config = GenerationConfig(
    input_source='large_spec.json',
    stream_processing=True,
    chunk_size=1000
)
```

### 调试模式

启用详细日志：

```bash
export SWAGGER_LOG_LEVEL=DEBUG
swagger-parser generate all api.json
```

查看性能指标：

```python
from swagger_parser.logging import performance_monitor

# 启用性能监控
with performance_monitor.monitor("debug"):
    result = generator.generate_all('api.json', 'output/')

# 导出性能报告
performance_monitor.export_metrics('json')
```

## 🌟 最佳实践

### 项目结构

```
my_project/
├── specs/                 # OpenAPI 规范文件
├── models/               # 生成的模型文件
├── tests/                # 生成的测试文件
├── templates/            # 自定义模板
├── config/               # 配置文件
│   ├── swagger-config.yaml
│   └── .env
└── scripts/              # 构建脚本
    └── generate.py
```

### CI/CD 集成

```yaml
# .github/workflows/generate.yml
name: Generate API Code

on:
  push:
    paths:
      - 'specs/*.json'

jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'

      - name: Install swagger-parser
        run: pip install swagger-parser[templates]

      - name: Generate code
        run: |
          swagger-parser generate all specs/api.json generated/

      - name: Commit generated code
        run: |
          git config --local user.email "action@github.com"
          git config --local user.name "GitHub Action"
          git add generated/
          git commit -m "chore: update generated code" || echo "No changes to commit"
```

### 版本管理

使用语义化版本：

- **MAJOR**: 不兼容的 API 更改
- **MINOR**: 向后兼容的功能新增
- **PATCH**: 向后兼容的错误修复

### 测试策略

```python
# tests/test_integration.py
def test_full_workflow():
    """测试完整的工作流"""
    generator = Generator()

    # 生成代码
    result = generator.generate_all('specs/api.json', 'generated/')

    # 验证生成的文件
    assert result.success
    assert len(result.files_generated) > 0

    # 验证生成的代码可以导入
    import sys
    sys.path.insert(0, 'generated')
    try:
        import models.schema_models
        import testcase.test_api
        print("✅ 所有生成的代码都可以正常导入")
    except ImportError as e:
        pytest.fail(f"生成的代码无法导入: {e}")
```

### 性能优化建议

1. **启用缓存**: 对于频繁使用的规范
2. **使用异步处理**: 对于大型规范
3. **分批处理**: 对于包含多个端点的规范
4. **监控性能**: 定期检查性能指标

```python
# 性能优化配置
config = AppConfig(
    cache={
        'enabled': True,
        'ttl': 3600,
        'strategy': 'lru',
        'capacity': 50
    },
    async_processing={
        'enabled': True,
        'max_concurrent': 4
    },
    monitoring={
        'enabled': True,
        'metrics_export': 'prometheus'
    }
)
```

## 📞 获取帮助

如果您遇到问题或需要帮助：

1. 查看 [常见问题](faq.md)
2. 搜索 [问题跟踪器](https://github.com/your-org/swagger-parser/issues)
3. 加入 [讨论区](https://github.com/your-org/swagger-parser/discussions)
4. 查看完整的 [API 文档](api_reference.md)

## 📝 许可证

本项目采用 MIT 许可证。详见 [LICENSE](../LICENSE) 文件。
