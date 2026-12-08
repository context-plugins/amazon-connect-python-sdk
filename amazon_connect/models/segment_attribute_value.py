from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SegmentAttributeValue(SdkBaseModel):
    value_string: Optional[str] = Field(default=UNSET, alias="ValueString")
    """The value of a segment attribute."""

    value_map: Optional[dict[str, SegmentAttributeValue]] = Field(default=UNSET, alias="ValueMap")
    """The value of a segment attribute."""

    value_integer: Optional[int] = Field(default=UNSET, alias="ValueInteger")
    """The value of a segment attribute."""

    value_list: Optional[list[SegmentAttributeValue]] = Field(default=UNSET, alias="ValueList")
    """The value of a segment attribute. This is only supported for system-defined attributes, not for user-defined
    attributes."""

    value_arn: Optional[str] = Field(default=UNSET, alias="ValueArn")
    """The value of a segment attribute that has to be a valid ARN. This is only supported for system-defined
    attributes, not for user-defined attributes."""


class SegmentAttributeValueDict(TypedDict):
    value_string: NotRequired[str]
    value_map: NotRequired[dict[str, SegmentAttributeValueDict]]
    value_integer: NotRequired[int]
    value_list: NotRequired[list[SegmentAttributeValueDict]]
    value_arn: NotRequired[str]
