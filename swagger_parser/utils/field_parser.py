"""
Field type parsing utilities.
"""

# Define TypeConvert locally to avoid circular imports
from enum import Enum

class TypeConvert(Enum):
    """类型转换枚举"""
    string = "str"
    integer = "int"
    array = "List"
    boolean = "bool"
    object = "dict"
    number = "float"
    list_int = "List[int]"
    list_str = "List[str]"
    list_float = "List[float]"
    list_bool = "List[bool]"
    list_object = "List[dict]"


def field_type_parse(field_dict: dict) -> str:
    """
    Parse field type from OpenAPI field definition.

    Args:
        field_dict: Field definition from OpenAPI schema

    Returns:
        Parsed field type as string
    """
    field_type = field_dict.get("type")

    if not field_type:
        # Handle $ref references
        ref = field_dict.get("$ref")
        if ref:
            return ref.split("/")[-1]
        return "str"  # Default fallback

    if field_type == "array":
        # Handle array types
        items = field_dict.get("items", {})
        item_type = items.get("type")

        if item_type:
            # Simple array of primitive types
            return f"List[{TypeConvert[item_type].value}]"
        else:
            # Array of objects or $ref
            ref = items.get("$ref")
            if ref:
                return f"List[{ref.split('/')[-1]}]"
            # Fallback for complex items
            return "List[dict]"

    elif field_type in TypeConvert.__members__:
        # Simple type conversion
        return TypeConvert[field_type].value

    else:
        # Unknown type, return as string
        return "str"
