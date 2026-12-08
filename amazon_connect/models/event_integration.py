from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_filter import EventFilter, EventFilterDict


class EventIntegration(SdkBaseModel):
    event_integration_arn: Optional[str] = Field(default=UNSET, alias="EventIntegrationArn")
    """The Amazon Resource Name (ARN) of the event integration."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event integration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The event integration description."""

    event_filter: Optional[EventFilter] = Field(default=UNSET, alias="EventFilter")
    event_bridge_bus: Optional[str] = Field(default=UNSET, alias="EventBridgeBus")
    """The Amazon EventBridge bus for the event integration."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1",
    "key2":"value2"} }."""


class EventIntegrationDict(TypedDict):
    event_integration_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    event_filter: NotRequired[EventFilterDict]
    event_bridge_bus: NotRequired[str]
    tags: NotRequired[dict[str, str]]
