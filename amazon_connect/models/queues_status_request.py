from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_enabled import StatusEnabledOrStr


class QueuesStatusRequest(SdkBaseModel):
    status: StatusEnabledOrStr = Field(alias="Status")
    """The status of the queue."""


class QueuesStatusRequestDict(TypedDict):
    status: StatusEnabledOrStr
