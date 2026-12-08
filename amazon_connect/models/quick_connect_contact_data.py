from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.quick_connect_type_amazon_connect_service_contacts_api import (
    QuickConnectTypeAmazonConnectServiceContactsApiOrStr,
)


class QuickConnectContactData(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The contact ID for quick connect contact data."""

    initiation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InitiationTimestamp")
    """Timestamp when the quick connect contact was initiated."""

    quick_connect_id: Optional[str] = Field(default=UNSET, alias="QuickConnectId")
    """The quick connect ID."""

    quick_connect_name: Optional[str] = Field(default=UNSET, alias="QuickConnectName")
    """The name of the quick connect."""

    quick_connect_type: Optional[QuickConnectTypeAmazonConnectServiceContactsApiOrStr] = Field(
        default=UNSET, alias="QuickConnectType"
    )
    """The type of the quick connect."""


class QuickConnectContactDataDict(TypedDict):
    contact_id: NotRequired[str]
    initiation_timestamp: NotRequired[RFC3339DateTime]
    quick_connect_id: NotRequired[str]
    quick_connect_name: NotRequired[str]
    quick_connect_type: NotRequired[QuickConnectTypeAmazonConnectServiceContactsApiOrStr]
