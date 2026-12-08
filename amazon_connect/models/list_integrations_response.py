from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_integration_item import ListIntegrationItem, ListIntegrationItemDict


class ListIntegrationsResponse(SdkBaseModel):
    items: Optional[list[ListIntegrationItem]] = Field(default=UNSET, alias="Items")
    """The list of ListIntegrations instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous ListIntegrations API call."""


class ListIntegrationsResponseDict(TypedDict):
    items: NotRequired[list[ListIntegrationItemDict]]
    next_token: NotRequired[str]
