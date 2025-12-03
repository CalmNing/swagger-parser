"""
模式处理工具。
"""

from typing import Dict, Any, List
# 为兼容性定义本地类
class SchemaField:
    """兼容性模式字段。"""
    def __init__(self, field_name: str, field_type=None, field_description=None, field_required=None):
        self.field_name = field_name
        self.field_type = field_type
        self.field_description = field_description
        self.field_required = field_required

class SchemaModel:
    """兼容性模式模型。"""
    def __init__(self, class_name: str, field=None):
        self.class_name = class_name
        self.field = field or []

class Result:
    """兼容性结果容器。"""
    def __init__(self, result=None):
        self.result = result or []
from .field_parser import field_type_parse


def process_schemas(schemas: Dict[str, Any]) -> Result:
    """
    将 OpenAPI 模式处理为 SchemaModel 对象。

    参数:
        schemas: 来自 OpenAPI 规范的模式

    返回:
        包含已处理的 SchemaModel 对象的结果
    """
    result = Result(result=[])

    for class_name, schema_def in schemas.items():
        schema_model = SchemaModel(class_name=class_name)

        # Process properties
        properties = schema_def.get("properties", {})
        required_fields = schema_def.get("required", [])

        for field_name, field_def in properties.items():
            field_type = field_type_parse(field_def)
            field_description = field_def.get("description") or field_def.get("title", "")
            field_required = field_name in required_fields

            schema_field = SchemaField(
                field_name=field_name,
                field_type=field_type,
                field_description=field_description,
                field_required=field_required
            )

            schema_model.field.append(schema_field)

        result.result.append(schema_model)

    return result
