from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitHistoricalMetric(str, Enum):
    """The unit for the metric."""

    SECONDS = "SECONDS"
    COUNT = "COUNT"
    PERCENT = "PERCENT"

    __str__ = str.__str__


UnitHistoricalMetricOrStr: TypeAlias = Annotated[UnitHistoricalMetric | str, open_enum_validator(UnitHistoricalMetric)]
