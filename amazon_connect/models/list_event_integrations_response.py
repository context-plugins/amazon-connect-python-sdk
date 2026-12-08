from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_integration import EventIntegration, EventIntegrationDict


class ListEventIntegrationsResponse(SdkBaseModel):
    event_integrations: Optional[list[EventIntegration]] = Field(default=UNSET, alias="EventIntegrations")
    """The event integrations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListEventIntegrationsResponseDict(TypedDict):
    event_integrations: NotRequired[list[EventIntegrationDict]]
    next_token: NotRequired[str]
