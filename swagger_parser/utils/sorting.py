"""
Utilities for sorting classes by dependencies.
"""

from typing import List, Set
# Define local classes for compatibility
class SchemaModel:
    """Schema model for compatibility."""
    def __init__(self, class_name: str, field=None):
        self.class_name = class_name
        self.field = field or []

class Result:
    """Result container for compatibility."""
    def __init__(self, result=None):
        self.result = result or []


def get_dependencies(schema_model: SchemaModel) -> List[str]:
    """
    Extract all custom class dependencies from a schema model.

    Args:
        schema_model: The schema model to analyze

    Returns:
        List of dependency class names
    """
    dependencies = set()

    for field in schema_model.field or []:
        if not field.field_type:
            continue

        field_type = field.field_type

        # Handle List types
        if field_type.startswith('List[') and field_type.endswith(']'):
            inner_type = field_type[5:-1]
            # Only add if it's not a built-in type
            if inner_type not in ['str', 'int', 'float', 'bool', 'dict']:
                dependencies.add(inner_type)
        # Handle direct custom types
        elif field_type not in ['str', 'int', 'float', 'bool', 'dict']:
            dependencies.add(field_type)

    return list(dependencies)


def sorted_class(result: Result) -> Result:
    """
    Sort schema models by their dependencies using topological sort.

    Args:
        result: The result containing schema models to sort

    Returns:
        Result with models sorted by dependencies
    """
    if not result.result:
        return result

    # Build dependency graph
    models = {model.class_name: model for model in result.result}
    graph = {name: set(get_dependencies(model)) for name, model in models.items()}

    # Topological sort
    visited = set()
    temp_visited = set()
    order = []

    def visit(node: str):
        if node in temp_visited:
            raise ValueError(f"Circular dependency detected involving {node}")
        if node in visited:
            return

        temp_visited.add(node)

        # Visit all dependencies first
        for dep in graph.get(node, set()):
            if dep in models:  # Only visit if it's a model we have
                visit(dep)

        temp_visited.remove(node)
        visited.add(node)
        order.append(node)

    # Visit all nodes
    for node in graph:
        if node not in visited:
            visit(node)

    # Reorder the result based on topological sort
    sorted_models = [models[name] for name in reversed(order) if name in models]

    # Add any models that weren't in the dependency graph
    remaining_models = [model for model in result.result if model.class_name not in order or model.class_name not in models]
    sorted_models.extend(remaining_models)

    result.result = sorted_models
    return result
