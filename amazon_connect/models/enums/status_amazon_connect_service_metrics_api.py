from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceMetricsApi(str, Enum):
    """The publish status of the metric. Valid values: PUBLISHED | SAVED."""

    PUBLISHED = "PUBLISHED"
    SAVED = "SAVED"

    __str__ = str.__str__


StatusAmazonConnectServiceMetricsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceMetricsApi | str, open_enum_validator(StatusAmazonConnectServiceMetricsApi)
]
