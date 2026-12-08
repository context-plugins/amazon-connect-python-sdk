from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .predefined_attribute import PredefinedAttribute, PredefinedAttributeDict


class SearchPredefinedAttributesResponse(SdkBaseModel):
    predefined_attributes: Optional[list[PredefinedAttribute]] = Field(default=UNSET, alias="PredefinedAttributes")
    """Predefined attributes matched by the search criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    approximate_total_count: Optional[int] = Field(default=UNSET, alias="ApproximateTotalCount")
    """The approximate number of predefined attributes which matched your search query."""


class SearchPredefinedAttributesResponseDict(TypedDict):
    predefined_attributes: NotRequired[list[PredefinedAttributeDict]]
    next_token: NotRequired[str]
    approximate_total_count: NotRequired[int]
