from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_range import ProfileRange, ProfileRangeDict
from .profile_threshold import ProfileThreshold, ProfileThresholdDict


class Conditions(SdkBaseModel):
    range_: Optional[ProfileRange] = Field(default=UNSET, alias="Range")
    object_count: Optional[int] = Field(default=UNSET, alias="ObjectCount")
    """The number of profile objects used for the calculated attribute."""

    threshold: Optional[ProfileThreshold] = Field(default=UNSET, alias="Threshold")


class ConditionsDict(TypedDict):
    range_: NotRequired[ProfileRangeDict]
    object_count: NotRequired[int]
    threshold: NotRequired[ProfileThresholdDict]
