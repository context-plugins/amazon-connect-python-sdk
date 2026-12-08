from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_time_zone_config import LocalTimeZoneConfig, LocalTimeZoneConfigDict
from .time_window import TimeWindow, TimeWindowDict


class CommunicationTimeConfig(SdkBaseModel):
    local_time_zone_config: LocalTimeZoneConfig = Field(alias="localTimeZoneConfig")
    telephony: Optional[TimeWindow] = UNSET
    sms: Optional[TimeWindow] = UNSET
    email: Optional[TimeWindow] = UNSET
    whats_app: Optional[TimeWindow] = Field(default=UNSET, alias="whatsApp")


class CommunicationTimeConfigDict(TypedDict):
    local_time_zone_config: LocalTimeZoneConfigDict
    telephony: NotRequired[TimeWindowDict]
    sms: NotRequired[TimeWindowDict]
    email: NotRequired[TimeWindowDict]
    whats_app: NotRequired[TimeWindowDict]
