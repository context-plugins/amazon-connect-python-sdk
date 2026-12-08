from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_awsmanaged import TypeAwsmanagedOrStr


class SecurityProfileSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the security profile."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the security profile."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the security profile."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""

    type_: Optional[TypeAwsmanagedOrStr] = Field(default=UNSET, alias="Type")
    """The type of the security profile: AWS_MANAGED or CUSTOMER_MANAGED."""


class SecurityProfileSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    type_: NotRequired[TypeAwsmanagedOrStr]
