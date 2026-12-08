from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutboundEmailConfig(SdkBaseModel):
    outbound_email_address_id: Optional[str] = Field(default=UNSET, alias="OutboundEmailAddressId")
    """The identifier of the email address."""


class OutboundEmailConfigDict(TypedDict):
    outbound_email_address_id: NotRequired[str]
