from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alias_configuration import AliasConfiguration, AliasConfigurationDict


class DescribeEmailAddressResponse(SdkBaseModel):
    email_address_id: Optional[str] = Field(default=UNSET, alias="EmailAddressId")
    """The identifier of the email address."""

    email_address_arn: Optional[str] = Field(default=UNSET, alias="EmailAddressArn")
    """The Amazon Resource Name (ARN) of the email address."""

    email_address: Optional[str] = Field(default=UNSET, alias="EmailAddress")
    """The email address, including the domain."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of email address"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the email address."""

    create_timestamp: Optional[str] = Field(default=UNSET, alias="CreateTimestamp")
    """The email address creation timestamp in ISO 8601 Datetime."""

    modified_timestamp: Optional[str] = Field(default=UNSET, alias="ModifiedTimestamp")
    """The email address last modification timestamp in ISO 8601 Datetime."""

    alias_configurations: Optional[list[AliasConfiguration]] = Field(default=UNSET, alias="AliasConfigurations")
    """A list of alias configurations associated with this email address. Contains details about email addresses that
    forward to this primary email address. The list can contain at most one alias configuration per email address."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class DescribeEmailAddressResponseDict(TypedDict):
    email_address_id: NotRequired[str]
    email_address_arn: NotRequired[str]
    email_address: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    create_timestamp: NotRequired[str]
    modified_timestamp: NotRequired[str]
    alias_configurations: NotRequired[list[AliasConfigurationDict]]
    tags: NotRequired[dict[str, str]]
