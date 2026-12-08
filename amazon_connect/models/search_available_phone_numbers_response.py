from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .available_number_summary import AvailableNumberSummary, AvailableNumberSummaryDict


class SearchAvailablePhoneNumbersResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    available_numbers_list: Optional[list[AvailableNumberSummary]] = Field(default=UNSET, alias="AvailableNumbersList")
    """A list of available phone numbers that you can claim to your Connect Customer instance or traffic distribution
    group."""


class SearchAvailablePhoneNumbersResponseDict(TypedDict):
    next_token: NotRequired[str]
    available_numbers_list: NotRequired[list[AvailableNumberSummaryDict]]
