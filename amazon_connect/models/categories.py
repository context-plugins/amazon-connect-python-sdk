from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .category_details import CategoryDetails, CategoryDetailsDict


class Categories(SdkBaseModel):
    matched_categories: list[str] = Field(alias="MatchedCategories")
    """The category rules that have been matched in the analyzed segment."""

    matched_details: dict[str, CategoryDetails] = Field(alias="MatchedDetails")
    """The category rule that was matched and when it occurred in the transcript."""


class CategoriesDict(TypedDict):
    matched_categories: list[str]
    matched_details: dict[str, CategoryDetailsDict]
