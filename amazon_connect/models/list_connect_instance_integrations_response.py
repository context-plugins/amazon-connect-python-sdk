from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .integration_summary import IntegrationSummary, IntegrationSummaryDict


class ListConnectInstanceIntegrationsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    integration_summary_list: Optional[list[IntegrationSummary]] = Field(default=UNSET, alias="integrationSummaryList")


class ListConnectInstanceIntegrationsResponseDict(TypedDict):
    next_token: NotRequired[str]
    integration_summary_list: NotRequired[list[IntegrationSummaryDict]]
