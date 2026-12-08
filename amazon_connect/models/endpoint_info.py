from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_connect_service_contacts_api import TypeAmazonConnectServiceContactsApiOrStr


class EndpointInfo(SdkBaseModel):
    type_: Optional[TypeAmazonConnectServiceContactsApiOrStr] = Field(default=UNSET, alias="Type")
    """Type of endpoint."""

    address: Optional[str] = Field(default=UNSET, alias="Address")
    """Address of the endpoint."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """Display name of the endpoint."""


class EndpointInfoDict(TypedDict):
    type_: NotRequired[TypeAmazonConnectServiceContactsApiOrStr]
    address: NotRequired[str]
    display_name: NotRequired[str]
