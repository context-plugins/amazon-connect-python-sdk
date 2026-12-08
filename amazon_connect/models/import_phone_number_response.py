from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportPhoneNumberResponse(SdkBaseModel):
    phone_number_id: Optional[str] = Field(default=UNSET, alias="PhoneNumberId")
    """A unique identifier for the phone number."""

    phone_number_arn: Optional[str] = Field(default=UNSET, alias="PhoneNumberArn")
    """The Amazon Resource Name (ARN) of the phone number."""


class ImportPhoneNumberResponseDict(TypedDict):
    phone_number_id: NotRequired[str]
    phone_number_arn: NotRequired[str]
