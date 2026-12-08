from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_integration_association import EventIntegrationAssociation, EventIntegrationAssociationDict


class ListEventIntegrationAssociationsResponse(SdkBaseModel):
    event_integration_associations: Optional[list[EventIntegrationAssociation]] = Field(
        default=UNSET, alias="EventIntegrationAssociations"
    )
    """The event integration associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListEventIntegrationAssociationsResponseDict(TypedDict):
    event_integration_associations: NotRequired[list[EventIntegrationAssociationDict]]
    next_token: NotRequired[str]
