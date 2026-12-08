from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .integration_association_summary import IntegrationAssociationSummary, IntegrationAssociationSummaryDict


class ListIntegrationAssociationsResponse(SdkBaseModel):
    integration_association_summary_list: Optional[list[IntegrationAssociationSummary]] = Field(
        default=UNSET, alias="IntegrationAssociationSummaryList"
    )
    """The associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListIntegrationAssociationsResponseDict(TypedDict):
    integration_association_summary_list: NotRequired[list[IntegrationAssociationSummaryDict]]
    next_token: NotRequired[str]
