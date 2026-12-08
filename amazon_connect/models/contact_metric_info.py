from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.name import NameOrStr


class ContactMetricInfo(SdkBaseModel):
    name: NameOrStr = Field(alias="Name")
    """The name of the metric to retrieve. Supported values are POSITION_IN_QUEUE (returns the contact's current
    position in the queue) and ESTIMATED_WAIT_TIME (returns the predicted wait time in seconds)."""


class ContactMetricInfoDict(TypedDict):
    name: NameOrStr
