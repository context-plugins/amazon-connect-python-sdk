from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.match_type_name_criteria import MatchTypeNameCriteriaOrStr


class NameCriteria(SdkBaseModel):
    search_text: list[str] = Field(alias="SearchText")
    """The words or phrases used to match the contact name."""

    match_type: MatchTypeNameCriteriaOrStr = Field(alias="MatchType")
    """The match type combining name search criteria using multiple search texts in a name criteria."""


class NameCriteriaDict(TypedDict):
    search_text: list[str]
    match_type: MatchTypeNameCriteriaOrStr
