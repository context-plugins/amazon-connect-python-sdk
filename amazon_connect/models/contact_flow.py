from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_connect_service_contact_flows_api import StateAmazonConnectServiceContactFlowsApiOrStr
from .enums.status_amazon_connect_service_contact_flows_api import StatusAmazonConnectServiceContactFlowsApiOrStr
from .enums.type_amazon_connect_service_contact_flows_api import TypeAmazonConnectServiceContactFlowsApiOrStr


class ContactFlow(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the flow."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the flow."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the flow."""

    type_: Optional[TypeAmazonConnectServiceContactFlowsApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of the flow. For descriptions of the available types, see Choose a flow type in the Connect Customer
    Administrator Guide."""

    state: Optional[StateAmazonConnectServiceContactFlowsApiOrStr] = Field(default=UNSET, alias="State")
    """The type of flow."""

    status: Optional[StatusAmazonConnectServiceContactFlowsApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the flow."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow."""

    content: Optional[str] = Field(default=UNSET, alias="Content")
    """The JSON string that represents the content of the flow. For an example, see Example flow in Connect Customer
    Flow language. Length Constraints: Minimum length of 1. Maximum length of 256000."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    flow_content_sha256: Optional[str] = Field(default=UNSET, alias="FlowContentSha256")
    """Indicates the checksum value of the flow content."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The identifier of the flow version."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """The description of the flow version."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time at which the flow was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The region in which the flow was last modified"""


class ContactFlowDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeAmazonConnectServiceContactFlowsApiOrStr]
    state: NotRequired[StateAmazonConnectServiceContactFlowsApiOrStr]
    status: NotRequired[StatusAmazonConnectServiceContactFlowsApiOrStr]
    description: NotRequired[str]
    content: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    flow_content_sha256: NotRequired[str]
    version: NotRequired[int]
    version_description: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
