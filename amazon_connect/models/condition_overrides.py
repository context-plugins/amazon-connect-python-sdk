from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .range_override import RangeOverride, RangeOverrideDict


class ConditionOverrides(SdkBaseModel):
    range_: Optional[RangeOverride] = Field(default=UNSET, alias="Range")


class ConditionOverridesDict(TypedDict):
    range_: NotRequired[RangeOverrideDict]
