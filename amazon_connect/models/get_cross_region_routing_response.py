from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCrossRegionRoutingResponse(SdkBaseModel):
    isolated_regions: Optional[list[str]] = Field(default=UNSET, alias="IsolatedRegions")
    """The list of Regions for which cross-region routing is currently disabled (isolated). When a Region appears in
    this list, contacts originating in that Region will not be routed to agents in other Regions, and agents in that
    Region will not receive contacts from other Regions."""


class GetCrossRegionRoutingResponseDict(TypedDict):
    isolated_regions: NotRequired[list[str]]
