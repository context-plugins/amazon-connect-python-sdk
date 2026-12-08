from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participant_capabilities import ParticipantCapabilities, ParticipantCapabilitiesDict


class AllowedCapabilities(SdkBaseModel):
    customer: Optional[ParticipantCapabilities] = Field(default=UNSET, alias="Customer")
    agent: Optional[ParticipantCapabilities] = Field(default=UNSET, alias="Agent")


class AllowedCapabilitiesDict(TypedDict):
    customer: NotRequired[ParticipantCapabilitiesDict]
    agent: NotRequired[ParticipantCapabilitiesDict]
