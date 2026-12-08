from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_config import EmailAddressConfig, EmailAddressConfigDict


class QueuesAssociateEmailAddressesRequest(SdkBaseModel):
    email_addresses_config: list[EmailAddressConfig] = Field(alias="EmailAddressesConfig")
    """Configuration list containing the email addresses to associate with the queue. Each configuration specifies an
    email address ID that should be linked to this queue for routing purposes."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class QueuesAssociateEmailAddressesRequestDict(TypedDict):
    email_addresses_config: list[EmailAddressConfigDict]
    client_token: NotRequired[str]
