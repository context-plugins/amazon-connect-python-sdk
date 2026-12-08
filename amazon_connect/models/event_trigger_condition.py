from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.logical_operator import LogicalOperatorOrStr
from .event_trigger_dimension import EventTriggerDimension, EventTriggerDimensionDict


class EventTriggerCondition(SdkBaseModel):
    event_trigger_dimensions: list[EventTriggerDimension] = Field(alias="EventTriggerDimensions")
    """A list of dimensions to be evaluated for the event."""

    logical_operator: LogicalOperatorOrStr = Field(alias="LogicalOperator")
    """The operator used to combine multiple dimensions."""


class EventTriggerConditionDict(TypedDict):
    event_trigger_dimensions: list[EventTriggerDimensionDict]
    logical_operator: LogicalOperatorOrStr
