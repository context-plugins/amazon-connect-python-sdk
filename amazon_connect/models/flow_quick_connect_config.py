from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FlowQuickConnectConfig(SdkBaseModel):
    contact_flow_id: str = Field(alias="ContactFlowId")
    """The contact flow ID for the quick connect configuration."""


class FlowQuickConnectConfigDict(TypedDict):
    contact_flow_id: str
