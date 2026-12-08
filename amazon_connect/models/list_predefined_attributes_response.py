from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .predefined_attribute_summary import PredefinedAttributeSummary, PredefinedAttributeSummaryDict


class ListPredefinedAttributesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""

    predefined_attribute_summary_list: Optional[list[PredefinedAttributeSummary]] = Field(
        default=UNSET, alias="PredefinedAttributeSummaryList"
    )
    """Summary of the predefined attributes."""


class ListPredefinedAttributesResponseDict(TypedDict):
    next_token: NotRequired[str]
    predefined_attribute_summary_list: NotRequired[list[PredefinedAttributeSummaryDict]]
