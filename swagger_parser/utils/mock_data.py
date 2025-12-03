"""
Mock data generation utilities.
"""

import random
import string
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Union


def generate_mock_value(field_type: str, field_name: Optional[str] = None) -> Any:
    """
    Generate mock value based on field type and name.

    Args:
        field_type: The field type (e.g., 'str', 'int', 'List[str]')
        field_name: Optional field name for smarter generation

    Returns:
        Generated mock value
    """
    # Handle Optional types (Union with None)
    base_type = field_type.split('|')[0].strip() if '|' in field_type else field_type.strip()

    # Handle List types
    if base_type.startswith("List[") and base_type.endswith("]"):
        inner_type = base_type[5:-1]
        return _generate_list_mock_value(inner_type, field_name)

    # Handle basic types
    if base_type == "str":
        return _generate_string_mock_value(field_name)
    elif base_type == "int":
        return _generate_int_mock_value(field_name)
    elif base_type == "float":
        return _generate_float_mock_value()
    elif base_type == "bool":
        return _generate_bool_mock_value()
    elif base_type == "dict":
        return {}

    # For custom types (model references), return None
    # The actual instance creation happens elsewhere
    return None


def _generate_string_mock_value(field_name: Optional[str]) -> str:
    """Generate mock string value."""
    if field_name:
        name_lower = field_name.lower()

        # Smart generation based on field name
        if "email" in name_lower:
            return f"user{random.randint(1, 1000)}@example.com"
        elif "phone" in name_lower or "mobile" in name_lower:
            return f"138{random.randint(10000000, 99999999)}"
        elif "name" in name_lower:
            return f"测试名称 {random.randint(1, 100)}"
        elif "desc" in name_lower or "description" in name_lower:
            return f"测试描述 {random.randint(1, 100)}"
        elif "url" in name_lower:
            return f"https://example.com/{random.randint(1, 1000)}"
        elif "uuid" in name_lower or "id" in name_lower:
            return ''.join(random.choices(string.ascii_lowercase + string.digits, k=32))
        elif "code" in name_lower:
            return f"CODE{random.randint(1000, 9999)}"
        elif "address" in name_lower:
            cities = ["北京", "上海", "广州", "深圳", "杭州"]
            return random.choice(cities)

    # Default string generation
    return f"test_{random.randint(1, 1000)}"


def _generate_int_mock_value(field_name: Optional[str]) -> int:
    """Generate mock integer value."""
    if field_name:
        name_lower = field_name.lower()

        if "status" in name_lower:
            return random.choice([0, 1, 2])
        elif "page" in name_lower or "num" in name_lower:
            return random.randint(1, 10)
        elif "size" in name_lower or "limit" in name_lower:
            return random.choice([10, 20, 50, 100])
        elif "age" in name_lower:
            return random.randint(18, 80)
        elif "year" in name_lower:
            return random.randint(2000, 2024)
        elif "month" in name_lower:
            return random.randint(1, 12)
        elif "day" in name_lower:
            return random.randint(1, 28)

    return random.randint(1, 100)


def _generate_float_mock_value() -> float:
    """Generate mock float value."""
    return round(random.uniform(1.0, 100.0), 2)


def _generate_bool_mock_value() -> bool:
    """Generate mock boolean value."""
    return random.choice([True, False])


def _generate_list_mock_value(inner_type: str, field_name: Optional[str]) -> List[Any]:
    """Generate mock list value."""
    list_length = random.randint(1, 5)

    if inner_type == "str":
        return [f"项目_{i+1}" for i in range(list_length)]
    elif inner_type == "int":
        return [random.randint(1, 100) for _ in range(list_length)]
    elif inner_type == "float":
        return [round(random.uniform(1.0, 100.0), 2) for _ in range(list_length)]
    elif inner_type == "bool":
        return [random.choice([True, False]) for _ in range(list_length)]
    else:
        # For complex types, return empty list
        # The actual object creation happens elsewhere
        return []


def generate_mock_data_for_model(model_class: type) -> Any:
    """
    Generate mock data instance for a given model class.

    Args:
        model_class: The model class to generate data for

    Returns:
        Instance of the model class with mock data
    """
    if not hasattr(model_class, '__annotations__'):
        return model_class()

    field_values = {}
    annotations = model_class.__annotations__

    for field_name, field_type in annotations.items():
        # Skip private attributes
        if field_name.startswith('_'):
            continue

        # Convert type annotation to string for processing
        field_type_str = _type_annotation_to_string(field_type)

        # Generate mock value
        mock_value = generate_mock_value(field_type_str, field_name)
        if mock_value is not None:
            field_values[field_name] = mock_value

    try:
        return model_class(**field_values)
    except Exception:
        # Fallback to empty instance if creation fails
        return model_class()


def _type_annotation_to_string(field_type: Any) -> str:
    """
    Convert type annotation to string representation.

    Args:
        field_type: Type annotation

    Returns:
        String representation of the type
    """
    # Handle typing constructs
    if hasattr(field_type, '__origin__'):
        if hasattr(field_type, '__args__'):
            args = field_type.__args__

            if getattr(field_type, '_name', None) == 'List':
                inner_type = args[0]
                if hasattr(inner_type, '__name__'):
                    return f"List[{inner_type.__name__}]"
                else:
                    return f"List[{str(inner_type)}]"
            elif str(field_type).startswith('typing.Union'):
                # Handle Optional[X] which is Union[X, None]
                non_none_args = [arg for arg in args if arg is not type(None)]
                if non_none_args:
                    first_arg = non_none_args[0]
                    if hasattr(first_arg, '__name__'):
                        return first_arg.__name__
                    else:
                        return str(first_arg)

    # Handle basic types
    if hasattr(field_type, '__name__'):
        return field_type.__name__

    return str(field_type)
