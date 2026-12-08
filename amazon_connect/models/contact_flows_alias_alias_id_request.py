from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactFlowsAliasAliasIdRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the alias."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the alias."""

    contact_flow_version: Optional[int] = Field(default=UNSET, alias="ContactFlowVersion")
    """The version of the flow."""


class ContactFlowsAliasAliasIdRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    contact_flow_version: NotRequired[int]
