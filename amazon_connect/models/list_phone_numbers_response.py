from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .phone_number_summary import PhoneNumberSummary, PhoneNumberSummaryDict


class ListPhoneNumbersResponse(SdkBaseModel):
    phone_number_summary_list: Optional[list[PhoneNumberSummary]] = Field(default=UNSET, alias="PhoneNumberSummaryList")
    """Information about the phone numbers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListPhoneNumbersResponseDict(TypedDict):
    phone_number_summary_list: NotRequired[list[PhoneNumberSummaryDict]]
    next_token: NotRequired[str]
