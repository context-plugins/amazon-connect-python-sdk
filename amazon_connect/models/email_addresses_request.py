from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailAddressesRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the email address."""

    email_address: str = Field(alias="EmailAddress")
    """The email address, including the domain."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of email address"""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class EmailAddressesRequestDict(TypedDict):
    description: NotRequired[str]
    email_address: str
    display_name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
