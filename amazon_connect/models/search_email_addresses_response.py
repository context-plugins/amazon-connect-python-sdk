from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_metadata import EmailAddressMetadata, EmailAddressMetadataDict


class SearchEmailAddressesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    email_addresses: Optional[list[EmailAddressMetadata]] = Field(default=UNSET, alias="EmailAddresses")
    """List of email addresses matching SearchFilter and SearchCriteria"""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The total number of email addresses which matched your search query."""


class SearchEmailAddressesResponseDict(TypedDict):
    next_token: NotRequired[str]
    email_addresses: NotRequired[list[EmailAddressMetadataDict]]
    approximate_total_count: NotRequired[int]
