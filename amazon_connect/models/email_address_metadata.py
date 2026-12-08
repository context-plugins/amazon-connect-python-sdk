from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alias_configuration import AliasConfiguration, AliasConfigurationDict


class EmailAddressMetadata(SdkBaseModel):
    email_address_id: Optional[str] = Field(default=UNSET, alias="EmailAddressId")
    """The identifier of the email address."""

    email_address_arn: Optional[str] = Field(default=UNSET, alias="EmailAddressArn")
    """The Amazon Resource Name (ARN) of the email address."""

    email_address: Optional[str] = Field(default=UNSET, alias="EmailAddress")
    """The email address, including the domain."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the email address."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of email address."""

    alias_configurations: Optional[list[AliasConfiguration]] = Field(default=UNSET, alias="AliasConfigurations")
    """A list of alias configurations for this email address, showing which email addresses forward to this primary
    address. Each configuration contains the email address ID of an alias that forwards emails to this address."""


class EmailAddressMetadataDict(TypedDict):
    email_address_id: NotRequired[str]
    email_address_arn: NotRequired[str]
    email_address: NotRequired[str]
    description: NotRequired[str]
    display_name: NotRequired[str]
    alias_configurations: NotRequired[list[AliasConfigurationDict]]
