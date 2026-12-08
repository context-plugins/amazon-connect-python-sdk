from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Consolidation(SdkBaseModel):
    matching_attributes_list: list[list[str]] = Field(alias="MatchingAttributesList")
    """A list of matching criteria."""


class ConsolidationDict(TypedDict):
    matching_attributes_list: list[list[str]]
