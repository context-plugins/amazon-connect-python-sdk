from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_connect_service_contact_flow_modules_api import (
    StateAmazonConnectServiceContactFlowModulesApiOrStr,
)
from .enums.status_amazon_connect_service_contact_flow_modules_api import (
    StatusAmazonConnectServiceContactFlowModulesApiOrStr,
)
from .external_invocation_configuration import ExternalInvocationConfiguration, ExternalInvocationConfigurationDict


class ContactFlowModule(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN)."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the flow module."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the flow module."""

    content: Optional[str] = Field(default=UNSET, alias="Content")
    """The JSON string that represents the content of the flow. For an example, see Example flow in Connect Customer
    Flow language."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow module."""

    state: Optional[StateAmazonConnectServiceContactFlowModulesApiOrStr] = Field(default=UNSET, alias="State")
    """The type of flow module."""

    status: Optional[StatusAmazonConnectServiceContactFlowModulesApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the flow module."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    flow_module_content_sha256: Optional[str] = Field(default=UNSET, alias="FlowModuleContentSha256")
    """Hash of the module content for integrity verification."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the flow module."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """Description of the version."""

    settings: Optional[str] = Field(default=UNSET, alias="Settings")
    """The configuration settings for the flow module."""

    external_invocation_configuration: Optional[ExternalInvocationConfiguration] = Field(
        default=UNSET, alias="ExternalInvocationConfiguration"
    )


class ContactFlowModuleDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    content: NotRequired[str]
    description: NotRequired[str]
    state: NotRequired[StateAmazonConnectServiceContactFlowModulesApiOrStr]
    status: NotRequired[StatusAmazonConnectServiceContactFlowModulesApiOrStr]
    tags: NotRequired[dict[str, str]]
    flow_module_content_sha256: NotRequired[str]
    version: NotRequired[int]
    version_description: NotRequired[str]
    settings: NotRequired[str]
    external_invocation_configuration: NotRequired[ExternalInvocationConfigurationDict]
