from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .outbound_email_config import OutboundEmailConfig, OutboundEmailConfigDict


class QueuesOutboundEmailConfigRequest(SdkBaseModel):
    outbound_email_config: OutboundEmailConfig = Field(alias="OutboundEmailConfig")


class QueuesOutboundEmailConfigRequestDict(TypedDict):
    outbound_email_config: OutboundEmailConfigDict
