from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonConnectServiceMetricsApi(str, Enum):
    """The type of the filter. Valid values: METRIC_LEVEL | RESOURCE_LEVEL."""

    METRIC_LEVEL = "METRIC_LEVEL"
    RESOURCE_LEVEL = "RESOURCE_LEVEL"

    __str__ = str.__str__


TypeAmazonConnectServiceMetricsApiOrStr: TypeAlias = Annotated[
    TypeAmazonConnectServiceMetricsApi | str, open_enum_validator(TypeAmazonConnectServiceMetricsApi)
]
