from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContactFlowVersionSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the flow version."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """The description of the flow version."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The identifier of the flow version."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class ContactFlowVersionSummaryDict(TypedDict):
    arn: NotRequired[str]
    version_description: NotRequired[str]
    version: NotRequired[int]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
