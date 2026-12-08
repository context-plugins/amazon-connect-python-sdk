from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_phone_numbers_summary import ListPhoneNumbersSummary, ListPhoneNumbersSummaryDict


class ListPhoneNumbersV2Response(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    list_phone_numbers_summary_list: Optional[list[ListPhoneNumbersSummary]] = Field(
        default=UNSET, alias="ListPhoneNumbersSummaryList"
    )
    """Information about phone numbers that have been claimed to your Connect Customer instances or traffic distribution
    groups."""


class ListPhoneNumbersV2ResponseDict(TypedDict):
    next_token: NotRequired[str]
    list_phone_numbers_summary_list: NotRequired[list[ListPhoneNumbersSummaryDict]]
