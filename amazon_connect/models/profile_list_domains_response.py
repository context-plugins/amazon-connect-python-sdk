from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_domain_item import ListDomainItem, ListDomainItemDict


class ProfileListDomainsResponse(SdkBaseModel):
    items: Optional[list[ListDomainItem]] = Field(default=UNSET, alias="Items")
    """The list of ListDomains instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous ListDomains API call."""


class ProfileListDomainsResponseDict(TypedDict):
    items: NotRequired[list[ListDomainItemDict]]
    next_token: NotRequired[str]
