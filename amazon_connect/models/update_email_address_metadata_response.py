from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateEmailAddressMetadataResponse(SdkBaseModel):
    email_address_id: Optional[str] = Field(default=UNSET, alias="EmailAddressId")
    """The identifier of the email address."""

    email_address_arn: Optional[str] = Field(default=UNSET, alias="EmailAddressArn")
    """The Amazon Resource Name (ARN) of the email address."""


class UpdateEmailAddressMetadataResponseDict(TypedDict):
    email_address_id: NotRequired[str]
    email_address_arn: NotRequired[str]
