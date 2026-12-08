from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_trigger_condition import EventTriggerCondition, EventTriggerConditionDict
from .event_trigger_limits import EventTriggerLimits, EventTriggerLimitsDict


class DomainsEventTriggersRequest(SdkBaseModel):
    object_type_name: str = Field(alias="ObjectTypeName")
    """The unique name of the object type."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the event trigger."""

    event_trigger_conditions: list[EventTriggerCondition] = Field(alias="EventTriggerConditions")
    """A list of conditions that determine when an event should trigger the destination."""

    segment_filter: Optional[str] = Field(default=UNSET, alias="SegmentFilter")
    """The destination is triggered only for profiles that meet the criteria of a segment definition."""

    event_trigger_limits: Optional[EventTriggerLimits] = Field(default=UNSET, alias="EventTriggerLimits")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """An array of key-value pairs to apply to this resource."""


class DomainsEventTriggersRequestDict(TypedDict):
    object_type_name: str
    description: NotRequired[str]
    event_trigger_conditions: list[EventTriggerConditionDict]
    segment_filter: NotRequired[str]
    event_trigger_limits: NotRequired[EventTriggerLimitsDict]
    tags: NotRequired[dict[str, str]]
