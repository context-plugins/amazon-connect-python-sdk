from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContactFlowAliasInfo(SdkBaseModel):
    contact_flow_id: Optional[str] = Field(default=UNSET, alias="ContactFlowId")
    """The identifier of the flow."""

    contact_flow_arn: Optional[str] = Field(default=UNSET, alias="ContactFlowArn")
    """The Amazon Resource Name (ARN) of the flow."""

    alias_id: Optional[str] = Field(default=UNSET, alias="AliasId")
    """The identifier of the alias."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the flow."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the alias."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the alias."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""


class ContactFlowAliasInfoDict(TypedDict):
    contact_flow_id: NotRequired[str]
    contact_flow_arn: NotRequired[str]
    alias_id: NotRequired[str]
    version: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
    last_modified_region: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
