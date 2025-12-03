"""
OpenAPI 规范和生成结果的数据模型。
"""

from typing import Dict, Any, List, Optional
from pathlib import Path
from pydantic import BaseModel, validator, Field
from enum import Enum


class OpenAPIVersion(str, Enum):
    """支持的 OpenAPI 版本。"""
    V3_0_0 = "3.0.0"
    V3_0_1 = "3.0.1"
    V3_0_2 = "3.0.2"
    V3_0_3 = "3.0.3"
    V3_1_0 = "3.1.0"


class OutputFormat(str, Enum):
    """支持的输出格式。"""
    PYTHON = "python"
    JSON = "json"
    YAML = "yaml"


class GenerationTarget(str, Enum):
    """生成目标。"""
    MODELS = "models"
    TESTS = "tests"
    BOTH = "both"


class OpenAPISpec(BaseModel):
    """带验证的 OpenAPI 规范模型。"""

    openapi: str = Field(..., description="OpenAPI 版本")
    info: Dict[str, Any] = Field(..., description="API 信息")
    paths: Dict[str, Any] = Field(..., description="API 路径")
    components: Optional[Dict[str, Any]] = Field(default_factory=dict, description="可重用组件")

    @validator('openapi')
    def validate_openapi_version(cls, v):
        """验证 OpenAPI 版本是否受支持。"""
        if not v.startswith('3.'):
            raise ValueError(f'不支持的 OpenAPI 版本: {v}。仅支持 3.x 版本。')
        return v

    @validator('paths')
    def validate_paths_not_empty(cls, v):
        """验证路径是否为空。"""
        if not v:
            raise ValueError('OpenAPI 规范必须至少包含一个路径')
        return v


class GenerationConfig(BaseModel):
    """代码生成配置。"""

    input_source: str = Field(..., description="输入源（文件路径或 URL）")
    output_dir: Path = Field(default=Path("generated"), description="输出目录")
    target: GenerationTarget = Field(default=GenerationTarget.BOTH, description="生成目标")

    # 模型生成选项
    models_output_file: str = Field(default="models/schema_models.py", description="模型输出文件")
    include_models: bool = Field(default=True, description="生成模型")

    # 测试生成选项
    tests_output_dir: str = Field(default="testcase", description="测试输出目录")
    include_tests: bool = Field(default=True, description="生成测试")

    # 模板选项
    template_dir: Path = Field(default=Path("templates"), description="模板目录")
    template_engine: str = Field(default="mustache", description="使用的模板引擎")

    # 代码生成选项
    base_url: Optional[str] = Field(default=None, description="API 测试的基础 URL")
    timeout: int = Field(default=30, description="测试的请求超时时间")
    generate_json: bool = Field(default=False, description="生成中间 JSON")

    class Config:
        arbitrary_types_allowed = True


class GenerationResult(BaseModel):
    """生成操作的结果。"""

    success: bool = Field(default=True, description="生成是否成功")
    files_generated: List[Path] = Field(default_factory=list, description="生成的文件列表")
    errors: List[str] = Field(default_factory=list, description="错误消息列表")
    warnings: List[str] = Field(default_factory=list, description="警告消息列表")
    execution_time: float = Field(default=0.0, description="执行时间（秒）")

    def add_error(self, error: str):
        """添加错误消息。"""
        self.errors.append(error)
        self.success = False

    def add_warning(self, warning: str):
        """添加警告消息。"""
        self.warnings.append(warning)

    def add_file(self, file_path: Path):
        """添加生成的文件。"""
        self.files_generated.append(file_path)
