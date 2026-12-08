from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_contact_flows_request import StatusContactFlowsRequestOrStr
from .enums.type_amazon_connect_service_contact_flows_api import TypeAmazonConnectServiceContactFlowsApiOrStr


class ContactFlowsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the flow."""

    type_: TypeAmazonConnectServiceContactFlowsApiOrStr = Field(alias="Type")
    """The type of the flow. For descriptions of the available types, see Choose a flow type in the Connect Customer
    Administrator Guide."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow."""

    content: str = Field(alias="Content")
    """The JSON string that represents the content of the flow. For an example, see Example flow in Connect Customer
    Flow language. Length Constraints: Minimum length of 1. Maximum length of 256000."""

    status: Optional[StatusContactFlowsRequestOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the flow status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content. the SAVED status does not initiate validation of the content. SAVED | PUBLISHED."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class ContactFlowsRequestDict(TypedDict):
    name: str
    type_: TypeAmazonConnectServiceContactFlowsApiOrStr
    description: NotRequired[str]
    content: str
    status: NotRequired[StatusContactFlowsRequestOrStr]
    tags: NotRequired[dict[str, str]]
