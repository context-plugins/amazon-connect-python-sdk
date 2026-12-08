from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventFilter(SdkBaseModel):
    source: str = Field(alias="Source")
    """The source of the events."""


class EventFilterDict(TypedDict):
    source: str
