from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associated_contact_summary import AssociatedContactSummary, AssociatedContactSummaryDict


class ListAssociatedContactsResponse(SdkBaseModel):
    contact_summary_list: Optional[list[AssociatedContactSummary]] = Field(default=UNSET, alias="ContactSummaryList")
    """List of the contact summary for all the contacts in contact tree associated with unique identifier."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListAssociatedContactsResponseDict(TypedDict):
    contact_summary_list: NotRequired[list[AssociatedContactSummaryDict]]
    next_token: NotRequired[str]
