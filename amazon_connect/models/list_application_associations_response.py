from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_association_summary import ApplicationAssociationSummary, ApplicationAssociationSummaryDict


class ListApplicationAssociationsResponse(SdkBaseModel):
    application_associations: Optional[list[ApplicationAssociationSummary]] = Field(
        default=UNSET, alias="ApplicationAssociations"
    )
    """List of Application Associations for the Application."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListApplicationAssociationsResponseDict(TypedDict):
    application_associations: NotRequired[list[ApplicationAssociationSummaryDict]]
    next_token: NotRequired[str]
