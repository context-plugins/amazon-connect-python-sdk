from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitAmazonConnectServiceMetricsApi(str, Enum):
    """The Unit parameter is not supported for custom metrics. The unit for the metric."""

    SECONDS = "SECONDS"
    COUNT = "COUNT"
    PERCENT = "PERCENT"

    __str__ = str.__str__


UnitAmazonConnectServiceMetricsApiOrStr: TypeAlias = Annotated[
    UnitAmazonConnectServiceMetricsApi | str, open_enum_validator(UnitAmazonConnectServiceMetricsApi)
]
