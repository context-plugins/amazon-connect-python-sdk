from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_type_searchable_contact_attributes import MatchTypeSearchableContactAttributesOrStr
from .searchable_contact_attributes_criteria import (
    SearchableContactAttributesCriteria,
    SearchableContactAttributesCriteriaDict,
)


class SearchableContactAttributes(SdkBaseModel):
    criteria: list[SearchableContactAttributesCriteria] = Field(alias="Criteria")
    """The list of criteria based on user-defined contact attributes that are configured for contact search."""

    match_type: Optional[MatchTypeSearchableContactAttributesOrStr] = Field(default=UNSET, alias="MatchType")
    """The match type combining search criteria using multiple searchable contact attributes."""


class SearchableContactAttributesDict(TypedDict):
    criteria: list[SearchableContactAttributesCriteriaDict]
    match_type: NotRequired[MatchTypeSearchableContactAttributesOrStr]
