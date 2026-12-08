from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_included_data import EventIncludedData, EventIncludedDataDict


class EventBridgeConfiguration(SdkBaseModel):
    enabled: bool
    """Indicates whether the to broadcast case event data to the customer."""

    included_data: Optional[EventIncludedData] = Field(default=UNSET, alias="includedData")


class EventBridgeConfigurationDict(TypedDict):
    enabled: bool
    included_data: NotRequired[EventIncludedDataDict]
