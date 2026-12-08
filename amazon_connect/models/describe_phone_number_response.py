from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .claimed_phone_number_summary import ClaimedPhoneNumberSummary, ClaimedPhoneNumberSummaryDict


class DescribePhoneNumberResponse(SdkBaseModel):
    claimed_phone_number_summary: Optional[ClaimedPhoneNumberSummary] = Field(
        default=UNSET, alias="ClaimedPhoneNumberSummary"
    )


class DescribePhoneNumberResponseDict(TypedDict):
    claimed_phone_number_summary: NotRequired[ClaimedPhoneNumberSummaryDict]
