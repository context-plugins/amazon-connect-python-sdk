from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_info import DeviceInfo, DeviceInfoDict
from .participant_capabilities import ParticipantCapabilities, ParticipantCapabilitiesDict


class Customer(SdkBaseModel):
    device_info: Optional[DeviceInfo] = Field(default=UNSET, alias="DeviceInfo")
    capabilities: Optional[ParticipantCapabilities] = Field(default=UNSET, alias="Capabilities")


class CustomerDict(TypedDict):
    device_info: NotRequired[DeviceInfoDict]
    capabilities: NotRequired[ParticipantCapabilitiesDict]
