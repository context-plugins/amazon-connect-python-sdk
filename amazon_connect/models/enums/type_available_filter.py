from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAvailableFilter(str, Enum):
    """The type of the filter. Valid values: METRIC_LEVEL | RESOURCE_LEVEL."""

    METRIC_LEVEL = "METRIC_LEVEL"
    RESOURCE_LEVEL = "RESOURCE_LEVEL"

    __str__ = str.__str__


TypeAvailableFilterOrStr: TypeAlias = Annotated[TypeAvailableFilter | str, open_enum_validator(TypeAvailableFilter)]
