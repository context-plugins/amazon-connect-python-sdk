from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_awsmanaged import TypeAwsmanagedOrStr


class SecurityProfileSearchSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the security profile."""

    organization_resource_id: Optional[str] = Field(default=UNSET, alias="OrganizationResourceId")
    """The organization resource identifier."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the security profile."""

    security_profile_name: Optional[str] = Field(default=UNSET, alias="SecurityProfileName")
    """The name of the security profile."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the security profile."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    type_: Optional[TypeAwsmanagedOrStr] = Field(default=UNSET, alias="Type")
    """The type of the security profile: AWS_MANAGED or CUSTOMER_MANAGED."""


class SecurityProfileSearchSummaryDict(TypedDict):
    id: NotRequired[str]
    organization_resource_id: NotRequired[str]
    arn: NotRequired[str]
    security_profile_name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    type_: NotRequired[TypeAwsmanagedOrStr]
