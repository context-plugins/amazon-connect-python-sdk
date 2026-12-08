from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QueuesDisassociateQuickConnectsRequest(SdkBaseModel):
    quick_connect_ids: list[str] = Field(alias="QuickConnectIds")
    """The quick connects to disassociate from the queue."""


class QueuesDisassociateQuickConnectsRequestDict(TypedDict):
    quick_connect_ids: list[str]
