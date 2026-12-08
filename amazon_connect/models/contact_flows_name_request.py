from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactFlowsNameRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the flow."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow."""


class ContactFlowsNameRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
