from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .channel_subtype_config import ChannelSubtypeConfig, ChannelSubtypeConfigDict


class V2CampaignsChannelSubtypeConfigRequest(SdkBaseModel):
    channel_subtype_config: ChannelSubtypeConfig = Field(alias="channelSubtypeConfig")


class V2CampaignsChannelSubtypeConfigRequestDict(TypedDict):
    channel_subtype_config: ChannelSubtypeConfigDict
