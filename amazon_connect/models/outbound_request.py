from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .channel_subtype_parameters import ChannelSubtypeParameters, ChannelSubtypeParametersDict


class OutboundRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    expiration_time: RFC3339DateTime = Field(alias="expirationTime")
    channel_subtype_parameters: ChannelSubtypeParameters = Field(alias="channelSubtypeParameters")
    """Exactly one member is set."""


class OutboundRequestDict(TypedDict):
    client_token: str
    expiration_time: RFC3339DateTime
    channel_subtype_parameters: ChannelSubtypeParametersDict
