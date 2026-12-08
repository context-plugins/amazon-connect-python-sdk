from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.include import IncludeOrStr
from .filter_group import FilterGroup, FilterGroupDict


class Filter(SdkBaseModel):
    include: IncludeOrStr = Field(alias="Include")
    """Define whether to include or exclude objects for Calculated Attributed calculation that fit the filter groups
    criteria."""

    groups: list[FilterGroup] = Field(alias="Groups")
    """Holds the list of Filter groups within the Filter definition."""


class FilterDict(TypedDict):
    include: IncludeOrStr
    groups: list[FilterGroupDict]
