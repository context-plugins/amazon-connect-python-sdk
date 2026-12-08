from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .communication_limits import CommunicationLimits, CommunicationLimitsDict


class InstanceCommunicationLimitsConfig(SdkBaseModel):
    all_channel_subtypes: Optional[CommunicationLimits] = Field(default=UNSET, alias="allChannelSubtypes")
    """Exactly one member is set."""


class InstanceCommunicationLimitsConfigDict(TypedDict):
    all_channel_subtypes: NotRequired[CommunicationLimitsDict]
