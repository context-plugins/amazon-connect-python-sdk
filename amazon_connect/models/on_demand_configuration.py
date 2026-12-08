from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OnDemandConfiguration(SdkBaseModel):
    start_time: str = Field(alias="StartTime")
    """The start time for data pull from the source as an Unix/epoch string in milliseconds"""

    end_time: Optional[str] = Field(default=UNSET, alias="EndTime")
    """The end time for data pull from the source as an Unix/epoch string in milliseconds"""


class OnDemandConfigurationDict(TypedDict):
    start_time: str
    end_time: NotRequired[str]
