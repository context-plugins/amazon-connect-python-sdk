from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_context import ChannelContext, ChannelContextDict


class EventTriggerContext(SdkBaseModel):
    source_event: Optional[str] = Field(default=UNSET, alias="sourceEvent")
    channel_context: Optional[ChannelContext] = Field(default=UNSET, alias="channelContext")


class EventTriggerContextDict(TypedDict):
    source_event: NotRequired[str]
    channel_context: NotRequired[ChannelContextDict]
