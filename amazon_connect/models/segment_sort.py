from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sort_attribute import SortAttribute, SortAttributeDict


class SegmentSort(SdkBaseModel):
    attributes: list[SortAttribute] = Field(alias="Attributes")
    """A list of attributes used to sort the segments and their ordering preferences."""


class SegmentSortDict(TypedDict):
    attributes: list[SortAttributeDict]
