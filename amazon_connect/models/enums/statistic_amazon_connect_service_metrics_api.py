from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticAmazonConnectServiceMetricsApi(str, Enum):
    """The statistic for the metric."""

    SUM = "SUM"
    MAX = "MAX"
    AVG = "AVG"

    __str__ = str.__str__


StatisticAmazonConnectServiceMetricsApiOrStr: TypeAlias = Annotated[
    StatisticAmazonConnectServiceMetricsApi | str, open_enum_validator(StatisticAmazonConnectServiceMetricsApi)
]
