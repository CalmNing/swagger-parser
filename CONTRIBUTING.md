# 贡献指南

感谢您对 swagger-parser 项目的兴趣！我们欢迎各种形式的贡献，包括错误修复、功能增强、文档改进等。

## 🚀 快速开始

### 开发环境设置

1. **克隆仓库**
   ```bash
   git clone https://github.com/your-org/swagger-parser.git
   cd swagger-parser
   ```

2. **创建虚拟环境**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # 或
   venv\Scripts\activate     # Windows
   ```

3. **安装依赖**
   ```bash
   pip install -e .[dev,templates]
   ```

4. **运行测试**
   ```bash
   pytest
   ```

### 项目结构

```
swagger-parser/
├── swagger_parser/          # 主包
│   ├── core/               # 核心抽象层
│   ├── parsers/            # 解析器实现
│   ├── generators/         # 生成器实现
│   ├── plugins/            # 插件系统
│   ├── config/             # 配置管理
│   ├── exceptions/         # 异常处理
│   ├── logging/            # 日志和监控
│   ├── utils/              # 工具函数
│   └── templates/          # 模板文件
├── tests/                  # 测试套件
├── templates/              # 模板目录
├── docs/                   # 文档
└── examples/               # 示例代码
```

## 🛠️ 开发工作流

### 1. 创建特性分支

```bash
git checkout -b feature/your-feature-name
# 或
git checkout -b fix/issue-number
```

### 2. 编写代码

- 遵循项目的代码规范
- 添加适当的类型注解
- 编写测试用例
- 更新文档

### 3. 代码质量检查

```bash
# 格式化代码
black swagger_parser tests
isort swagger_parser tests

# 检查代码质量
flake8 swagger_parser tests
mypy swagger_parser

# 运行测试
pytest --cov=swagger_parser --cov-report=html
```

### 4. 提交更改

```bash
git add .
git commit -m "feat: add new feature description"
```

遵循 [Conventional Commits](https://conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` 错误修复
- `docs:` 文档更新
- `style:` 代码格式调整
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建过程或工具配置

### 5. 创建 Pull Request

- 确保所有测试通过
- 提供详细的 PR 描述
- 链接相关的问题或特性请求

## 📝 编写测试

### 单元测试

```python
# tests/unit/test_your_feature.py
import pytest
from swagger_parser.your_module import YourClass


class TestYourClass:
    def test_some_functionality(self):
        # Arrange
        instance = YourClass()

        # Act
        result = instance.some_method()

        # Assert
        assert result == expected_value
```

### 集成测试

```python
# tests/integration/test_full_workflow.py
def test_full_generation_workflow():
    """测试完整的生成工作流"""
    from swagger_parser import Generator

    generator = Generator()
    result = generator.generate_all('spec.json', 'output/')

    assert result.success
    assert len(result.files_generated) > 0
```

### 测试运行

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest tests/unit/test_parsers.py

# 运行带覆盖率的测试
pytest --cov=swagger_parser --cov-report=html

# 运行性能测试
pytest tests/integration/ -k performance
```

## 🎯 代码规范

### Python 版本支持

项目支持 Python 3.8+，请确保代码兼容所有支持的版本。

### 类型注解

使用完整的类型注解：

```python
from typing import Dict, List, Optional, Any
from pydantic import BaseModel

def process_data(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """处理数据并返回结果列表"""
    pass
```

### 文档字符串

使用 Google 风格的文档字符串：

```python
def parse_openapi_spec(source: str) -> Dict[str, Any]:
    """
    解析 OpenAPI 规范文件。

    Args:
        source: 文件路径或 URL

    Returns:
        解析后的规范字典

    Raises:
        SwaggerParseError: 解析失败时抛出
    """
    pass
```

### 错误处理

- 使用项目自定义异常
- 提供有意义的错误消息
- 在适当的地方使用重试机制

```python
from swagger_parser.exceptions import SwaggerParseError, retry_network

@retry_network
def fetch_specification(url: str) -> Dict[str, Any]:
    """获取规范，支持重试"""
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        raise SwaggerParseError(f"Failed to fetch spec from {url}: {e}")
```

## 🔧 插件开发

### 创建自定义解析器

```python
from swagger_parser.core.interfaces import ParserStrategy
from swagger_parser.plugins import plugin_registry

class CustomParser(ParserStrategy):
    def parse(self, source: str) -> Dict[str, Any]:
        # 自定义解析逻辑
        pass

    def validate(self, spec: Dict[str, Any]) -> bool:
        # 自定义验证逻辑
        pass

# 注册插件
plugin_registry.register_parser('custom', CustomParser)
```

### 创建自定义生成器

```python
from swagger_parser.core.interfaces import GeneratorStrategy
from swagger_parser.plugins import plugin_registry

class CustomGenerator(GeneratorStrategy):
    def generate(self, spec: Dict[str, Any], config) -> str:
        # 自定义生成逻辑
        pass

    def get_output_path(self, config):
        # 返回输出路径
        pass

# 注册插件
plugin_registry.register_generator('custom', CustomGenerator)
```

## 📚 文档

### 更新 README

- 保持示例代码最新
- 添加新功能的说明
- 更新安装和使用说明

### API 文档

- 为所有公共 API 添加文档字符串
- 更新类型注解
- 提供使用示例

### 用户指南

在 `docs/` 目录中添加用户指南：

- 快速开始教程
- 高级用法示例
- 配置指南
- 故障排除

## 🔒 安全注意事项

- 不要提交敏感信息
- 使用安全的依赖版本
- 验证输入数据
- 遵循最小权限原则

## 📞 获取帮助

- 查看 [问题跟踪器](https://github.com/your-org/swagger-parser/issues)
- 加入我们的 [讨论区](https://github.com/your-org/swagger-parser/discussions)
- 查看 [文档](https://swagger-parser.readthedocs.io/)

## 🙏 贡献者协议

通过提交贡献，您同意遵守我们的 [贡献者协议](CONTRIBUTOR_AGREEMENT.md)。

感谢您的贡献！🎉
