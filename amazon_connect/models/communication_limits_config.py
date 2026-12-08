from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .communication_limits import CommunicationLimits, CommunicationLimitsDict


class CommunicationLimitsConfig(SdkBaseModel):
    all_channel_subtypes: Optional[CommunicationLimits] = Field(default=UNSET, alias="allChannelSubtypes")
    """Exactly one member is set."""

    instance_limits_handling: Optional[str] = Field(default=UNSET, alias="instanceLimitsHandling")


class CommunicationLimitsConfigDict(TypedDict):
    all_channel_subtypes: NotRequired[CommunicationLimitsDict]
    instance_limits_handling: NotRequired[str]
