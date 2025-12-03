"""
用于生成测试用例的 API 处理工具。
"""

import re
from typing import Dict, Any, List
from pypinyin import lazy_pinyin, Style

from .field_parser import field_type_parse


def process_apis(paths: Dict[str, Any], schemas: Dict[str, Any], tags: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """
    处理 API 路径并按标签分组以生成测试。

    参数:
        paths: 来自 OpenAPI 规范的 API 路径
        schemas: 模式定义
        tags: 标签定义

    返回:
        将标签名称映射到 API 定义列表的字典
    """
    apis_by_tag = {}

    for path, path_def in paths.items():
        for method, operation_def in path_def.items():
            if method.lower() not in ['get', 'post', 'put', 'delete', 'patch']:
                continue

            # Get operation details
            operation_id = operation_def.get('operationId', f"{method}_{path.replace('/', '_').strip('_')}")
            summary = operation_def.get('summary', operation_id)
            operation_tags = operation_def.get('tags', ['default'])

            # Process parameters
            parameters = operation_def.get('parameters', [])
            path_params, query_params, header_params = _process_parameters(parameters)

            # Process request body
            request_body = operation_def.get('requestBody', {})
            body_info = _process_request_body(request_body)

            # Create API definition
            api_def = {
                'operationId': operation_id,
                'summary': summary,
                'method': method.lower(),
                'path': path,
                'pathParams': path_params,
                'queryParams': query_params,
                'headerParams': header_params,
                'hasParams': bool(query_params),
                'hasHeaderParams': bool(header_params),
                'hasPathParams': bool(path_params),
                'hasBody': bool(body_info.get('bodyRef')),
                'bodyRef': body_info.get('bodyRef'),
                'apis': []  # For template compatibility
            }

            # Add example values
            _add_example_values(api_def, schemas)

            # Group by tags
            for tag in operation_tags:
                if tag not in apis_by_tag:
                    apis_by_tag[tag] = []
                apis_by_tag[tag].append(api_def)

    return apis_by_tag


def _process_parameters(parameters: List[Dict[str, Any]]) -> tuple:
    """
    Process OpenAPI parameters into categorized lists.

    Args:
        parameters: List of parameter definitions

    Returns:
        Tuple of (path_params, query_params, header_params)
    """
    path_params = []
    query_params = []
    header_params = []

    for param in parameters:
        param_def = {
            'name': param.get('name', ''),
            'required': param.get('required', False),
            'schema': param.get('schema', {}),
            'description': param.get('description', ''),
            'example': param.get('example'),
            'exampleValue': _generate_example_value(param.get('schema', {}), param.get('name'))
        }

        param_in = param.get('in', '')
        if param_in == 'path':
            path_params.append(param_def)
        elif param_in == 'query':
            query_params.append(param_def)
        elif param_in == 'header':
            header_params.append(param_def)

    return path_params, query_params, header_params


def _process_request_body(request_body: Dict[str, Any]) -> Dict[str, Any]:
    """
    Process OpenAPI request body.

    Args:
        request_body: Request body definition

    Returns:
        Dictionary with body processing information
    """
    body_info = {}

    if not request_body:
        return body_info

    content = request_body.get('content', {})

    # Find JSON content type
    json_content = content.get('application/json')
    if json_content:
        schema = json_content.get('schema', {})
        ref = schema.get('$ref')
        if ref:
            body_info['bodyRef'] = ref.split('/')[-1]

    return body_info


def _generate_example_value(schema: Dict[str, Any], field_name: str = None) -> str:
    """
    Generate example value for a schema.

    Args:
        schema: Schema definition
        field_name: Optional field name for smarter generation

    Returns:
        String representation of example value
    """
    schema_type = schema.get('type')

    if schema_type == 'string':
        if field_name and 'email' in field_name.lower():
            return '"user@example.com"'
        elif field_name and 'phone' in field_name.lower():
            return '"13800138000"'
        return '"test_string"'

    elif schema_type == 'integer':
        if field_name and 'status' in field_name.lower():
            return '1'
        return '123'

    elif schema_type == 'number':
        return '123.45'

    elif schema_type == 'boolean':
        return 'true'

    elif schema.get('$ref'):
        # For references, return the model name for import
        return f'"{schema["$ref"].split("/")[-1]}"'

    # Default
    return '"test_value"'


def _add_example_values(api_def: Dict[str, Any], schemas: Dict[str, Any]):
    """
    Add example values to API definition for template rendering.

    Args:
        api_def: API definition to modify
        schemas: Schema definitions
    """
    # This function ensures template compatibility
    # The example values are already added during parameter processing
    pass
