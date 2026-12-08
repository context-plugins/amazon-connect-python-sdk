from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactFlowModulesAliasAliasIdRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the alias."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the alias."""

    contact_flow_module_version: Optional[int] = Field(default=UNSET, alias="ContactFlowModuleVersion")
    """The version of the flow module."""


class ContactFlowModulesAliasAliasIdRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    contact_flow_module_version: NotRequired[int]
