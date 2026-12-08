from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SearchableSegmentAttributesCriteria(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key containing a searchable segment attribute."""

    values: list[str] = Field(alias="Values")
    """The list of values to search for within a searchable segment attribute."""


class SearchableSegmentAttributesCriteriaDict(TypedDict):
    key: str
    values: list[str]
