from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SearchableContactAttributesCriteria(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key containing a searchable user-defined contact attribute."""

    values: list[str] = Field(alias="Values")
    """The list of values to search for within a user-defined contact attribute."""


class SearchableContactAttributesCriteriaDict(TypedDict):
    key: str
    values: list[str]
