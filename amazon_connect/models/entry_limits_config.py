from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EntryLimitsConfig(SdkBaseModel):
    max_entry_count: int = Field(alias="maxEntryCount")
    """Maximum number of times a participant can enter the campaign. A value of 0 indicates unlimited entries. Values of
    1 or greater specify the exact number of entries allowed."""

    min_entry_interval: str = Field(alias="minEntryInterval")
    """Minimum time interval that must pass before a participant can enter the campaign again."""


class EntryLimitsConfigDict(TypedDict):
    max_entry_count: int
    min_entry_interval: str
