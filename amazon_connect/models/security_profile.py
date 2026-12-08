from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_awsmanaged import TypeAwsmanagedOrStr
from .granular_access_control_configuration import (
    GranularAccessControlConfiguration,
    GranularAccessControlConfigurationDict,
)


class SecurityProfile(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier for the security profile."""

    organization_resource_id: Optional[str] = Field(default=UNSET, alias="OrganizationResourceId")
    """The organization resource identifier for the security profile."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) for the security profile."""

    security_profile_name: Optional[str] = Field(default=UNSET, alias="SecurityProfileName")
    """The name for the security profile."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the security profile."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    allowed_access_control_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="AllowedAccessControlTags")
    """The list of tags that a security profile uses to restrict access to resources in Connect Customer."""

    tag_restricted_resources: Optional[list[str]] = Field(default=UNSET, alias="TagRestrictedResources")
    """The list of resources that a security profile applies tag restrictions to in Connect Customer."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""

    hierarchy_restricted_resources: Optional[list[str]] = Field(default=UNSET, alias="HierarchyRestrictedResources")
    """The list of resources that a security profile applies hierarchy restrictions to in Connect Customer. Following
    are acceptable ResourceNames: User."""

    allowed_access_control_hierarchy_group_id: Optional[str] = Field(
        default=UNSET, alias="AllowedAccessControlHierarchyGroupId"
    )
    """The identifier of the hierarchy group that a security profile uses to restrict access to resources in Connect
    Customer."""

    granular_access_control_configuration: Optional[GranularAccessControlConfiguration] = Field(
        default=UNSET, alias="GranularAccessControlConfiguration"
    )
    type_: Optional[TypeAwsmanagedOrStr] = Field(default=UNSET, alias="Type")
    """The type of the security profile: AWS_MANAGED or CUSTOMER_MANAGED."""


class SecurityProfileDict(TypedDict):
    id: NotRequired[str]
    organization_resource_id: NotRequired[str]
    arn: NotRequired[str]
    security_profile_name: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    allowed_access_control_tags: NotRequired[dict[str, str]]
    tag_restricted_resources: NotRequired[list[str]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    hierarchy_restricted_resources: NotRequired[list[str]]
    allowed_access_control_hierarchy_group_id: NotRequired[str]
    granular_access_control_configuration: NotRequired[GranularAccessControlConfigurationDict]
    type_: NotRequired[TypeAwsmanagedOrStr]
