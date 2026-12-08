from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_connect_service_contacts_api import StatusAmazonConnectServiceContactsApiOrStr


class AttachmentReference(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Identifier of the attachment reference."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The location path of the attachment reference."""

    status: Optional[StatusAmazonConnectServiceContactsApiOrStr] = Field(default=UNSET, alias="Status")
    """Status of the attachment reference type."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the attachment reference."""


class AttachmentReferenceDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
    status: NotRequired[StatusAmazonConnectServiceContactsApiOrStr]
    arn: NotRequired[str]
