from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailAddressesRequestUpdateEmailAddressMetadata(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the email address."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of email address."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class EmailAddressesRequestUpdateEmailAddressMetadataDict(TypedDict):
    description: NotRequired[str]
    display_name: NotRequired[str]
    client_token: NotRequired[str]
