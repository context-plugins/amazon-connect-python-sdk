from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.phone_number_country_code import PhoneNumberCountryCodeOrStr
from .enums.phone_number_type import PhoneNumberTypeOrStr


class PhoneNumberSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the phone number."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the phone number."""

    phone_number: Optional[str] = Field(default=UNSET, alias="PhoneNumber")
    """The phone number."""

    phone_number_type: Optional[PhoneNumberTypeOrStr] = Field(default=UNSET, alias="PhoneNumberType")
    """The type of phone number."""

    phone_number_country_code: Optional[PhoneNumberCountryCodeOrStr] = Field(
        default=UNSET, alias="PhoneNumberCountryCode"
    )
    """The ISO country code."""


class PhoneNumberSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    phone_number: NotRequired[str]
    phone_number_type: NotRequired[PhoneNumberTypeOrStr]
    phone_number_country_code: NotRequired[PhoneNumberCountryCodeOrStr]
