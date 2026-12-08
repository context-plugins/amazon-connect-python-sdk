from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContactFlowModuleAliasInfo(SdkBaseModel):
    contact_flow_module_id: Optional[str] = Field(default=UNSET, alias="ContactFlowModuleId")
    """The identifier of the flow module."""

    contact_flow_module_arn: Optional[str] = Field(default=UNSET, alias="ContactFlowModuleArn")
    """The Amazon Resource Name (ARN) of the flow module."""

    alias_id: Optional[str] = Field(default=UNSET, alias="AliasId")
    """The identifier of the alias."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the flow module."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the alias."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the alias."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""


class ContactFlowModuleAliasInfoDict(TypedDict):
    contact_flow_module_id: NotRequired[str]
    contact_flow_module_arn: NotRequired[str]
    alias_id: NotRequired[str]
    version: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
    last_modified_region: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
