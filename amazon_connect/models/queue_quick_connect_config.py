from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QueueQuickConnectConfig(SdkBaseModel):
    queue_id: str = Field(alias="QueueId")
    """The identifier for the queue."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow."""


class QueueQuickConnectConfigDict(TypedDict):
    queue_id: str
    contact_flow_id: str
