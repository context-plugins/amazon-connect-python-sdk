from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CrossRegionRoutingRequest(SdkBaseModel):
    isolated_all: bool = Field(alias="IsolatedAll")
    """Set to true to disable cross-region routing for all Regions associated with this instance. Set to false to
    re-enable cross-region routing."""


class CrossRegionRoutingRequestDict(TypedDict):
    isolated_all: bool
