from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainStats(SdkBaseModel):
    profile_count: Optional[int] = Field(default=UNSET, alias="ProfileCount")
    """The total number of profiles currently in the domain."""

    metering_profile_count: Optional[int] = Field(default=UNSET, alias="MeteringProfileCount")
    """The number of profiles that you are currently paying for in the domain. If you have more than 100 objects
    associated with a single profile, that profile counts as two profiles. If you have more than 200 objects, that
    profile counts as three, and so on."""

    object_count: Optional[int] = Field(default=UNSET, alias="ObjectCount")
    """The total number of objects in domain."""

    total_size: Optional[int] = Field(default=UNSET, alias="TotalSize")
    """The total size, in bytes, of all objects in the domain."""


class DomainStatsDict(TypedDict):
    profile_count: NotRequired[int]
    metering_profile_count: NotRequired[int]
    object_count: NotRequired[int]
    total_size: NotRequired[int]
