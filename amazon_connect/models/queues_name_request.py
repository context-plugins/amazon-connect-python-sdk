from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueuesNameRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the queue."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the queue."""


class QueuesNameRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
