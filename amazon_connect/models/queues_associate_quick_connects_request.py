from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QueuesAssociateQuickConnectsRequest(SdkBaseModel):
    quick_connect_ids: list[str] = Field(alias="QuickConnectIds")
    """The quick connects to associate with this queue."""


class QueuesAssociateQuickConnectsRequestDict(TypedDict):
    quick_connect_ids: list[str]
