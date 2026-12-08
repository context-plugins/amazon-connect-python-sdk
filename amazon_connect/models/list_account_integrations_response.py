from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_integration_item import ListIntegrationItem, ListIntegrationItemDict


class ListAccountIntegrationsResponse(SdkBaseModel):
    items: Optional[list[ListIntegrationItem]] = Field(default=UNSET, alias="Items")
    """The list of ListAccountIntegration instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous ListAccountIntegrations API call."""


class ListAccountIntegrationsResponseDict(TypedDict):
    items: NotRequired[list[ListIntegrationItemDict]]
    next_token: NotRequired[str]
