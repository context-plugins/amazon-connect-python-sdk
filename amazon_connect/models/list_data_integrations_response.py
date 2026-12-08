from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_integration_summary import DataIntegrationSummary, DataIntegrationSummaryDict


class ListDataIntegrationsResponse(SdkBaseModel):
    data_integrations: Optional[list[DataIntegrationSummary]] = Field(default=UNSET, alias="DataIntegrations")
    """The DataIntegrations associated with this account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListDataIntegrationsResponseDict(TypedDict):
    data_integrations: NotRequired[list[DataIntegrationSummaryDict]]
    next_token: NotRequired[str]
