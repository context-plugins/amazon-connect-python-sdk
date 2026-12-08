from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QuickConnectsNameRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the quick connect."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the quick connect."""


class QuickConnectsNameRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
