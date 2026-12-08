from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CommunicationLimit(SdkBaseModel):
    max_count_per_recipient: int = Field(alias="maxCountPerRecipient")
    """Maximum number of contacts allowed for a given target within the given frequency."""

    frequency: int
    """The number of days to consider with regards to this limit."""

    unit: str


class CommunicationLimitDict(TypedDict):
    max_count_per_recipient: int
    frequency: int
    unit: str
