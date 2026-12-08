from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RangeOverride(SdkBaseModel):
    start: int = Field(alias="Start")
    """The start time of when to include objects."""

    end: Optional[int] = Field(default=UNSET, alias="End")
    """The end time of when to include objects."""

    unit: Literal["DAYS"] = Field(default="DAYS", alias="Unit")
    """The unit for start and end."""


class RangeOverrideDict(TypedDict):
    start: int
    end: NotRequired[int]
    unit: Literal["DAYS"]
