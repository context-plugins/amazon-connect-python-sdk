from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_source_name import EventSourceNameOrStr


class RuleTriggerEventSource(SdkBaseModel):
    event_source_name: EventSourceNameOrStr = Field(alias="EventSourceName")
    """The name of the event source."""

    integration_association_id: Optional[str] = Field(default=UNSET, alias="IntegrationAssociationId")
    """The identifier for the integration association."""


class RuleTriggerEventSourceDict(TypedDict):
    event_source_name: EventSourceNameOrStr
    integration_association_id: NotRequired[str]
