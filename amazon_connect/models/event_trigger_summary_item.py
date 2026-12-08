from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EventTriggerSummaryItem(SdkBaseModel):
    object_type_name: Optional[str] = Field(default=UNSET, alias="ObjectTypeName")
    """The unique name of the object type."""

    event_trigger_name: Optional[str] = Field(default=UNSET, alias="EventTriggerName")
    """The unique name of the event trigger."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the event trigger."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the event trigger was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the event trigger was most recently updated."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """An array of key-value pairs to apply to this resource."""


class EventTriggerSummaryItemDict(TypedDict):
    object_type_name: NotRequired[str]
    event_trigger_name: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
