from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LocalTimeZoneConfig(SdkBaseModel):
    default_time_zone: Optional[str] = Field(default=UNSET, alias="defaultTimeZone")
    local_time_zone_detection: Optional[list[str]] = Field(default=UNSET, alias="localTimeZoneDetection")
    local_time_zone_detection_scope: Optional[str] = Field(default=UNSET, alias="localTimeZoneDetectionScope")


class LocalTimeZoneConfigDict(TypedDict):
    default_time_zone: NotRequired[str]
    local_time_zone_detection: NotRequired[list[str]]
    local_time_zone_detection_scope: NotRequired[str]
