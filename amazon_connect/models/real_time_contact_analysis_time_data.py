from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RealTimeContactAnalysisTimeData(SdkBaseModel):
    """Exactly one member is set."""

    absolute_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AbsoluteTime")
    """Time represented in ISO 8601 format: yyyy-MM-ddThh:mm:ss.SSSZ. For example, 2019-11-08T02:41:28.172Z."""


class RealTimeContactAnalysisTimeDataDict(TypedDict):
    absolute_time: NotRequired[RFC3339DateTime]
