from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WidgetDestination(SdkBaseModel):
    widget_id: str = Field(alias="WidgetId")
    """The identifier of the communication widget that delivers the notification to the customer's browser."""

    profile_id: str = Field(alias="ProfileId")
    """The identifier of the customer profile associated with the browser session that should receive the
    notification."""


class WidgetDestinationDict(TypedDict):
    widget_id: str
    profile_id: str
