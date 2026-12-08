from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .event_trigger_condition import EventTriggerCondition, EventTriggerConditionDict
from .event_trigger_limits import EventTriggerLimits, EventTriggerLimitsDict


class UpdateEventTriggerResponse(SdkBaseModel):
    event_trigger_name: Optional[str] = Field(default=UNSET, alias="EventTriggerName")
    """The unique name of the event trigger."""

    object_type_name: Optional[str] = Field(default=UNSET, alias="ObjectTypeName")
    """The unique name of the object type."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the event trigger."""

    event_trigger_conditions: Optional[list[EventTriggerCondition]] = Field(
        default=UNSET, alias="EventTriggerConditions"
    )
    """A list of conditions that determine when an event should trigger the destination."""

    segment_filter: Optional[str] = Field(default=UNSET, alias="SegmentFilter")
    """The destination is triggered only for profiles that meet the criteria of a segment definition."""

    event_trigger_limits: Optional[EventTriggerLimits] = Field(default=UNSET, alias="EventTriggerLimits")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the event trigger was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the event trigger was most recently updated."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """An array of key-value pairs to apply to this resource."""


class UpdateEventTriggerResponseDict(TypedDict):
    event_trigger_name: NotRequired[str]
    object_type_name: NotRequired[str]
    description: NotRequired[str]
    event_trigger_conditions: NotRequired[list[EventTriggerConditionDict]]
    segment_filter: NotRequired[str]
    event_trigger_limits: NotRequired[EventTriggerLimitsDict]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
