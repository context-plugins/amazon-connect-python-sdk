from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_filter import EventFilter, EventFilterDict


class EventIntegrationsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the event integration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the event integration."""

    event_filter: EventFilter = Field(alias="EventFilter")
    event_bridge_bus: str = Field(alias="EventBridgeBus")
    """The EventBridge bus."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1",
    "key2":"value2"} }."""


class EventIntegrationsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    event_filter: EventFilterDict
    event_bridge_bus: str
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
