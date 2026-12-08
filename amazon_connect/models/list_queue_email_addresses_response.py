from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .email_address_summary import EmailAddressSummary, EmailAddressSummaryDict


class ListQueueEmailAddressesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    email_address_metadata_list: Optional[list[EmailAddressSummary]] = Field(
        default=UNSET, alias="EmailAddressMetadataList"
    )
    """List of email address summary information for all email addresses associated with the queue. Each item contains
    the email address identifier, ARN, and configuration details."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when this resource was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where this resource was last modified."""


class ListQueueEmailAddressesResponseDict(TypedDict):
    next_token: NotRequired[str]
    email_address_metadata_list: NotRequired[list[EmailAddressSummaryDict]]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
