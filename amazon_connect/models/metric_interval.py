from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.interval import IntervalOrStr


class MetricInterval(SdkBaseModel):
    interval: Optional[IntervalOrStr] = Field(default=UNSET, alias="Interval")
    """The interval period provided in the API request."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp, in UNIX Epoch time format. Start time is based on the interval period selected."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The timestamp, in UNIX Epoch time format. End time is based on the interval period selected. For example, If
    IntervalPeriod is selected THIRTY_MIN, StartTime and EndTime in the API request differs by 1 day, then 48 results
    are returned in the response. Each result is aggregated by the 30 minutes period, with each StartTime and EndTime
    differing by 30 minutes."""


class MetricIntervalDict(TypedDict):
    interval: NotRequired[IntervalOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
