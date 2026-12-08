from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContactFlowModuleAliasSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the flow module alias."""

    alias_id: Optional[str] = Field(default=UNSET, alias="AliasId")
    """The identifier of the alias."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the flow module."""

    alias_name: Optional[str] = Field(default=UNSET, alias="AliasName")
    """The name of the alias."""

    alias_description: Optional[str] = Field(default=UNSET, alias="AliasDescription")
    """The description of the alias."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""


class ContactFlowModuleAliasSummaryDict(TypedDict):
    arn: NotRequired[str]
    alias_id: NotRequired[str]
    version: NotRequired[int]
    alias_name: NotRequired[str]
    alias_description: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
