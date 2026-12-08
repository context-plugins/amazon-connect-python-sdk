from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactFlowModulesContentRequest(SdkBaseModel):
    content: Optional[str] = Field(default=UNSET, alias="Content")
    """The JSON string that represents the content of the flow. For an example, see Example flow in Connect Customer
    Flow language."""

    settings: Optional[str] = Field(default=UNSET, alias="Settings")
    """Serialized JSON string of the flow module Settings schema."""


class ContactFlowModulesContentRequestDict(TypedDict):
    content: NotRequired[str]
    settings: NotRequired[str]
