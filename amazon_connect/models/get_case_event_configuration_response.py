from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .event_bridge_configuration import EventBridgeConfiguration, EventBridgeConfigurationDict


class GetCaseEventConfigurationResponse(SdkBaseModel):
    event_bridge: EventBridgeConfiguration = Field(alias="eventBridge")


class GetCaseEventConfigurationResponseDict(TypedDict):
    event_bridge: EventBridgeConfigurationDict
