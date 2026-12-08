from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .outbound_caller_config import OutboundCallerConfig, OutboundCallerConfigDict


class QueuesOutboundCallerConfigRequest(SdkBaseModel):
    outbound_caller_config: OutboundCallerConfig = Field(alias="OutboundCallerConfig")


class QueuesOutboundCallerConfigRequestDict(TypedDict):
    outbound_caller_config: OutboundCallerConfigDict
