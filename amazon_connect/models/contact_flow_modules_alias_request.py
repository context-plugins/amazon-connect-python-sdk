from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactFlowModulesAliasRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the alias."""

    contact_flow_module_version: int = Field(alias="ContactFlowModuleVersion")
    """The version of the flow module."""

    alias_name: str = Field(alias="AliasName")
    """The name of the alias."""


class ContactFlowModulesAliasRequestDict(TypedDict):
    description: NotRequired[str]
    contact_flow_module_version: int
    alias_name: str
