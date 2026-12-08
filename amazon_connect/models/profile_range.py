from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit import UnitOrStr
from .value_range import ValueRange, ValueRangeDict


class ProfileRange(SdkBaseModel):
    value: Optional[int] = Field(default=UNSET, alias="Value")
    """The amount of time of the specified unit."""

    unit: Optional[UnitOrStr] = Field(default=UNSET, alias="Unit")
    """The unit of time."""

    value_range: Optional[ValueRange] = Field(default=UNSET, alias="ValueRange")
    timestamp_source: Optional[str] = Field(default=UNSET, alias="TimestampSource")
    r"""An expression specifying the field in your JSON object from which the date should be parsed. The expression
    should follow the structure of \"{ObjectTypeName.}\". E.g. if your object type is MyType and source JSON is
    {"generatedAt": {"timestamp": "1737587945945"}}, then TimestampSource should be "{MyType.generatedAt.timestamp}"."""

    timestamp_format: Optional[str] = Field(default=UNSET, alias="TimestampFormat")
    """The format the timestamp field in your JSON object is specified. This value should be one of EPOCHMILLI (for Unix
    epoch timestamps with second/millisecond level precision) or ISO_8601 (following ISO_8601 format with
    second/millisecond level precision, with an optional offset of Z or in the format HH:MM or HHMM.). E.g. if your
    object type is MyType and source JSON is {"generatedAt": {"timestamp": "2001-07-04T12:08:56.235-0700"}}, then
    TimestampFormat should be "ISO_8601"."""


class ProfileRangeDict(TypedDict):
    value: NotRequired[int]
    unit: NotRequired[UnitOrStr]
    value_range: NotRequired[ValueRangeDict]
    timestamp_source: NotRequired[str]
    timestamp_format: NotRequired[str]
