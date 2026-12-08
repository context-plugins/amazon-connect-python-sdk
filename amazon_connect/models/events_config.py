from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .event_parameters import EventParameters, EventParametersDict


class EventsConfig(SdkBaseModel):
    event_parameters_list: list[EventParameters] = Field(alias="EventParametersList")
    """A list of event parameters configurations that specify how different event types should be handled."""


class EventsConfigDict(TypedDict):
    event_parameters_list: list[EventParametersDict]
