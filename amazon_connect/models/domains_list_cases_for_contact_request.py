from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainsListCasesForContactRequest(SdkBaseModel):
    contact_arn: str = Field(alias="contactArn")
    """A unique identifier of a contact in Connect Customer."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""


class DomainsListCasesForContactRequestDict(TypedDict):
    contact_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
