from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IntervalPeriod(str, Enum):
    """IntervalPeriod: An aggregated grouping applied to request metrics. Valid IntervalPeriod values are: FIFTEEN_MIN |
    THIRTY_MIN | HOUR | DAY | WEEK | TOTAL. For example, if IntervalPeriod is selected THIRTY_MIN, StartTime and EndTime
    differs by 1 day, then Connect Customer returns 48 results in the response. Each result is aggregated by the
    THIRTY_MIN period. By default Connect Customer aggregates results based on the TOTAL interval period. The following
    list describes restrictions on StartTime and EndTime based on what IntervalPeriod is requested. FIFTEEN_MIN: The
    difference between StartTime an"""

    FIFTEEN_MIN = "FIFTEEN_MIN"
    THIRTY_MIN = "THIRTY_MIN"
    HOUR = "HOUR"
    DAY = "DAY"
    WEEK = "WEEK"
    TOTAL = "TOTAL"

    __str__ = str.__str__


IntervalPeriodOrStr: TypeAlias = Annotated[IntervalPeriod | str, open_enum_validator(IntervalPeriod)]
