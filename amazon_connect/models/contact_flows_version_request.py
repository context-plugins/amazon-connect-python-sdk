from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ContactFlowsVersionRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow version."""

    flow_content_sha256: Optional[str] = Field(default=UNSET, alias="FlowContentSha256")
    """Indicates the checksum value of the flow content."""

    contact_flow_version: Optional[int] = Field(default=UNSET, alias="ContactFlowVersion")
    """The identifier of the flow version."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The Amazon Web Services Region where this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class ContactFlowsVersionRequestDict(TypedDict):
    description: NotRequired[str]
    flow_content_sha256: NotRequired[str]
    contact_flow_version: NotRequired[int]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
