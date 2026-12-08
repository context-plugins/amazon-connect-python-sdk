from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ai_agent import AiAgent, AiAgentDict
from .application import Application, ApplicationDict
from .flow_module import FlowModule, FlowModuleDict
from .granular_access_control_configuration import (
    GranularAccessControlConfiguration,
    GranularAccessControlConfigurationDict,
)


class SecurityProfilesRequest(SdkBaseModel):
    security_profile_name: str = Field(alias="SecurityProfileName")
    """The name of the security profile."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the security profile."""

    permissions: Optional[list[str]] = Field(default=UNSET, alias="Permissions")
    """Permissions assigned to the security profile. For a list of valid permissions, see List of security profile
    permissions."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    allowed_access_control_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="AllowedAccessControlTags")
    """The list of tags that a security profile uses to restrict access to resources in Connect Customer."""

    tag_restricted_resources: Optional[list[str]] = Field(default=UNSET, alias="TagRestrictedResources")
    """The list of resources that a security profile applies tag restrictions to in Connect Customer. For a list of
    Connect Customer resources that you can tag, see Add tags to resources in Connect Customer in the Connect Customer
    Administrator Guide."""

    applications: Optional[list[Application]] = Field(default=UNSET, alias="Applications")
    """A list of third-party applications or MCP Servers that the security profile will give access to."""

    hierarchy_restricted_resources: Optional[list[str]] = Field(default=UNSET, alias="HierarchyRestrictedResources")
    """The list of resources that a security profile applies hierarchy restrictions to in Connect Customer. Following
    are acceptable ResourceNames: User."""

    allowed_access_control_hierarchy_group_id: Optional[str] = Field(
        default=UNSET, alias="AllowedAccessControlHierarchyGroupId"
    )
    """The identifier of the hierarchy group that a security profile uses to restrict access to resources in Connect
    Customer."""

    allowed_flow_modules: Optional[list[FlowModule]] = Field(default=UNSET, alias="AllowedFlowModules")
    """A list of Flow Modules an AI Agent can invoke as a tool."""

    allowed_ai_agents: Optional[list[AiAgent]] = Field(default=UNSET, alias="AllowedAIAgents")
    """A list of AI agents that the security profile will give access to."""

    granular_access_control_configuration: Optional[GranularAccessControlConfiguration] = Field(
        default=UNSET, alias="GranularAccessControlConfiguration"
    )


class SecurityProfilesRequestDict(TypedDict):
    security_profile_name: str
    description: NotRequired[str]
    permissions: NotRequired[list[str]]
    tags: NotRequired[dict[str, str]]
    allowed_access_control_tags: NotRequired[dict[str, str]]
    tag_restricted_resources: NotRequired[list[str]]
    applications: NotRequired[list[ApplicationDict]]
    hierarchy_restricted_resources: NotRequired[list[str]]
    allowed_access_control_hierarchy_group_id: NotRequired[str]
    allowed_flow_modules: NotRequired[list[FlowModuleDict]]
    allowed_ai_agents: NotRequired[list[AiAgentDict]]
    granular_access_control_configuration: NotRequired[GranularAccessControlConfigurationDict]
