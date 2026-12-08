from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .segment_attribute_value import SegmentAttributeValue, SegmentAttributeValueDict


class ContactSearchSummarySegmentAttributeValue(SdkBaseModel):
    value_string: Optional[str] = Field(default=UNSET, alias="ValueString")
    """The value of a segment attribute represented as a string."""

    value_map: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="ValueMap")
    """The key and value of a segment attribute."""


class ContactSearchSummarySegmentAttributeValueDict(TypedDict):
    value_string: NotRequired[str]
    value_map: NotRequired[dict[str, SegmentAttributeValueDict]]
