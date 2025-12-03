# Swagger Parser v2.0

一个现代化的OpenAPI/Swagger规范解析和代码生成工具，具有高可扩展性、类型安全和性能优化。

## 🚀 主要特性

- **🔧 插件化架构**: 支持多种解析器、生成器和模板引擎
- **⚡ 高性能**: 内置缓存、异步处理和性能监控
- **🛡️ 类型安全**: 完整的类型注解和Pydantic数据验证
- **🎯 易于扩展**: 清晰的抽象层和接口设计
- **📊 可观测性**: 结构化日志和性能指标
- **🧪 完整测试**: 单元测试、集成测试和CI/CD流程

## 📦 安装

```bash
# 从源码安装
pip install -e .

# 或安装依赖
pip install -r requirements.txt
```

## 🚀 快速开始

### 基本用法

```python
from swagger_parser import Generator

# 创建生成器实例
generator = Generator()

# 生成Pydantic模型
result = generator.generate_models('swagger.json', 'models.py')

# 生成API测试
result = generator.generate_tests('swagger.json', 'tests/')

# 同时生成模型和测试
result = generator.generate_all('swagger.json', 'output/')
```

### 命令行使用

```bash
# 生成模型
swagger-parser generate models api.json -o output/

# 生成测试
swagger-parser generate tests api.json -o output/

# 生成所有内容
swagger-parser generate all api.json

# 使用异步处理
swagger-parser generate all api.json --async
```

## 🏗️ 架构设计

### 核心组件

```
swagger_parser/
├── core/                    # 核心抽象层
│   ├── interfaces.py       # 策略接口定义
│   ├── models.py          # 数据模型
│   └── parser.py          # 主解析器类
├── parsers/                # 解析器实现
│   └── openapi_parser.py  # OpenAPI规范解析器
├── generators/            # 生成器实现
│   ├── model_generator.py # Pydantic模型生成器
│   └── test_generator.py  # API测试生成器
├── plugins/               # 插件系统
│   ├── registry.py        # 插件注册器
│   └── template_engines/  # 模板引擎
├── config/                # 配置管理
├── exceptions/            # 异常处理
└── utils/                 # 工具函数
```

### 插件系统

支持自定义解析器、生成器和模板引擎：

```python
from swagger_parser.plugins import PluginRegistry
from swagger_parser.core.interfaces import ParserStrategy

class CustomParser(ParserStrategy):
    def parse(self, source: str) -> dict:
        # 自定义解析逻辑
        pass

# 注册插件
registry = PluginRegistry()
registry.register_parser('custom', CustomParser)
```

## ⚙️ 配置管理

### 环境变量配置

```bash
# .env 文件
SWAGGER_API_BASE_URL=https://api.example.com
SWAGGER_API_TIMEOUT=30
SWAGGER_TEMPLATE_ENGINE=mustache
SWAGGER_LOG_LEVEL=INFO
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
        'engine': 'jinja2'
    }
)
```

## 🎯 高级功能

### 缓存支持

```python
from swagger_parser.parsers import CachedOpenAPIParser

parser = CachedOpenAPIParser(cache_dir='.cache')
spec = parser.parse('swagger.json')  # 自动缓存结果
```

### 异步处理

```python
import asyncio
from swagger_parser.asyncio import async_generate

# 异步生成
result = await async_generate('swagger.json', config)
```

### 性能监控

```python
from swagger_parser.logging import performance_monitor

with performance_monitor.monitor("parsing"):
    spec = parser.parse('swagger.json')

metrics = performance_monitor.get_metrics_summary()
```

## 🧪 测试

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/unit/test_parsers.py

# 生成覆盖率报告
pytest --cov=swagger_parser --cov-report=html
```

## 📚 API 文档

### 核心类

#### Generator

```python
class Generator:
    def generate_models(self, input_source: str, output_path: str) -> GenerationResult:
        """生成Pydantic模型"""

    def generate_tests(self, input_source: str, output_dir: str) -> GenerationResult:
        """生成API测试"""

    def generate_all(self, input_source: str, output_dir: str) -> GenerationResult:
        """同时生成模型和测试"""
```

## 🔧 开发

### 环境设置

```bash
# 克隆仓库
git clone https://github.com/your-org/swagger-parser.git
cd swagger-parser

# 安装开发依赖
pip install -e .[dev]

# 运行测试
pytest
```

### 代码规范

项目使用以下工具确保代码质量：

- **Black**: 代码格式化
- **isort**: 导入排序
- **flake8**: 代码检查
- **mypy**: 类型检查

```bash
# 格式化代码
black swagger_parser tests
isort swagger_parser tests

# 检查代码
flake8 swagger_parser tests
mypy swagger_parser
```

## 🤝 贡献

欢迎贡献！请遵循以下步骤：

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证。

## 🙏 致谢

- [Pydantic](https://pydantic-docs.helpmanual.io/) - 数据验证
- [Requests](https://requests.readthedocs.io/) - HTTP客户端
- [PyYAML](https://pyyaml.org/) - YAML解析
- [Structlog](https://www.structlog.org/) - 结构化日志