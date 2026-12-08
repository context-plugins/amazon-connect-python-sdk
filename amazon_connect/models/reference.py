from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_connect_service_contacts_api import StatusAmazonConnectServiceContactsApiOrStr
from .enums.type_reference import TypeReferenceOrStr


class Reference(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A valid value for the reference. For example, for a URL reference, a formatted URL that is displayed to an agent
    in the Contact Control Panel (CCP)."""

    type_: TypeReferenceOrStr = Field(alias="Type")
    """The type of the reference. DATE must be of type Epoch timestamp."""

    status: Optional[StatusAmazonConnectServiceContactsApiOrStr] = Field(default=UNSET, alias="Status")
    """Status of the attachment reference type."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the reference"""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Relevant details why the reference was not successfully created."""


class ReferenceDict(TypedDict):
    value: NotRequired[str]
    type_: TypeReferenceOrStr
    status: NotRequired[StatusAmazonConnectServiceContactsApiOrStr]
    arn: NotRequired[str]
    status_reason: NotRequired[str]
