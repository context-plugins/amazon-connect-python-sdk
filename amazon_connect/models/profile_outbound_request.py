from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .event_trigger_context import EventTriggerContext, EventTriggerContextDict


class ProfileOutboundRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    profile_id: str = Field(alias="profileId")
    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationTime")
    event_trigger_context: Optional[EventTriggerContext] = Field(default=UNSET, alias="eventTriggerContext")


class ProfileOutboundRequestDict(TypedDict):
    client_token: str
    profile_id: str
    expiration_time: NotRequired[RFC3339DateTime]
    event_trigger_context: NotRequired[EventTriggerContextDict]
