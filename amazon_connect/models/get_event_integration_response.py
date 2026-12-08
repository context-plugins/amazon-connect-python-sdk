from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_filter import EventFilter, EventFilterDict


class GetEventIntegrationResponse(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event integration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the event integration."""

    event_integration_arn: Optional[str] = Field(default=UNSET, alias="EventIntegrationArn")
    """The Amazon Resource Name (ARN) for the event integration."""

    event_bridge_bus: Optional[str] = Field(default=UNSET, alias="EventBridgeBus")
    """The EventBridge bus."""

    event_filter: Optional[EventFilter] = Field(default=UNSET, alias="EventFilter")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1",
    "key2":"value2"} }."""


class GetEventIntegrationResponseDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    event_integration_arn: NotRequired[str]
    event_bridge_bus: NotRequired[str]
    event_filter: NotRequired[EventFilterDict]
    tags: NotRequired[dict[str, str]]
