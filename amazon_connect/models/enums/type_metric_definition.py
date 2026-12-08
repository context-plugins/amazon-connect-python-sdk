from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMetricDefinition(str, Enum):
    """The type of the metric. Valid values: AWS_MANAGED | CUSTOMER_MANAGED."""

    AWS_MANAGED = "AWS_MANAGED"
    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"

    __str__ = str.__str__


TypeMetricDefinitionOrStr: TypeAlias = Annotated[TypeMetricDefinition | str, open_enum_validator(TypeMetricDefinition)]
