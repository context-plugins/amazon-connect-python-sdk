from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeviceInfo(SdkBaseModel):
    platform_name: Optional[str] = Field(default=UNSET, alias="PlatformName")
    """Name of the platform that the participant used for the call."""

    platform_version: Optional[str] = Field(default=UNSET, alias="PlatformVersion")
    """Version of the platform that the participant used for the call."""

    operating_system: Optional[str] = Field(default=UNSET, alias="OperatingSystem")
    """Operating system that the participant used for the call."""


class DeviceInfoDict(TypedDict):
    platform_name: NotRequired[str]
    platform_version: NotRequired[str]
    operating_system: NotRequired[str]
