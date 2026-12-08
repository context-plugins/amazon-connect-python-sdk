from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .campaign_filters import CampaignFilters, CampaignFiltersDict


class V2CampaignsSummaryRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    filters: Optional[CampaignFilters] = UNSET


class V2CampaignsSummaryRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[CampaignFiltersDict]
