from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueuesDisassociateEmailAddressesRequest(SdkBaseModel):
    email_addresses_id: list[str] = Field(alias="EmailAddressesId")
    """List of email address identifiers to disassociate from the queue. These are the unique identifiers of email
    addresses that should no longer be routed to this queue."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class QueuesDisassociateEmailAddressesRequestDict(TypedDict):
    email_addresses_id: list[str]
    client_token: NotRequired[str]
