from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.phone_number_country_code import PhoneNumberCountryCodeOrStr
from .enums.phone_number_type import PhoneNumberTypeOrStr


class AvailableNumberSummary(SdkBaseModel):
    phone_number: Optional[str] = Field(default=UNSET, alias="PhoneNumber")
    """The phone number. Phone numbers are formatted [+] [country code] [subscriber number including area code]."""

    phone_number_country_code: Optional[PhoneNumberCountryCodeOrStr] = Field(
        default=UNSET, alias="PhoneNumberCountryCode"
    )
    """The ISO country code."""

    phone_number_type: Optional[PhoneNumberTypeOrStr] = Field(default=UNSET, alias="PhoneNumberType")
    """The type of phone number."""


class AvailableNumberSummaryDict(TypedDict):
    phone_number: NotRequired[str]
    phone_number_country_code: NotRequired[PhoneNumberCountryCodeOrStr]
    phone_number_type: NotRequired[PhoneNumberTypeOrStr]
