from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interval_period import IntervalPeriodOrStr


class IntervalDetails(SdkBaseModel):
    time_zone: Optional[str] = Field(default=UNSET, alias="TimeZone")
    """The timezone applied to requested metrics."""

    interval_period: Optional[IntervalPeriodOrStr] = Field(default=UNSET, alias="IntervalPeriod")
    """IntervalPeriod: An aggregated grouping applied to request metrics. Valid IntervalPeriod values are: FIFTEEN_MIN |
    THIRTY_MIN | HOUR | DAY | WEEK | TOTAL. For example, if IntervalPeriod is selected THIRTY_MIN, StartTime and EndTime
    differs by 1 day, then Connect Customer returns 48 results in the response. Each result is aggregated by the
    THIRTY_MIN period. By default Connect Customer aggregates results based on the TOTAL interval period. The following
    list describes restrictions on StartTime and EndTime based on what IntervalPeriod is requested. FIFTEEN_MIN: The
    difference between StartTime an"""


class IntervalDetailsDict(TypedDict):
    time_zone: NotRequired[str]
    interval_period: NotRequired[IntervalPeriodOrStr]
