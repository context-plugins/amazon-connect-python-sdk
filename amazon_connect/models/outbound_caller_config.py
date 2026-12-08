from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutboundCallerConfig(SdkBaseModel):
    outbound_caller_id_name: Optional[str] = Field(default=UNSET, alias="OutboundCallerIdName")
    """The caller ID name."""

    outbound_caller_id_number_id: Optional[str] = Field(default=UNSET, alias="OutboundCallerIdNumberId")
    """The caller ID number."""

    outbound_flow_id: Optional[str] = Field(default=UNSET, alias="OutboundFlowId")
    """The outbound whisper flow to be used during an outbound call."""


class OutboundCallerConfigDict(TypedDict):
    outbound_caller_id_name: NotRequired[str]
    outbound_caller_id_number_id: NotRequired[str]
    outbound_flow_id: NotRequired[str]
