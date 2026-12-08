from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Range(SdkBaseModel):
    min_proficiency_level: Optional[float] = Field(default=UNSET, alias="MinProficiencyLevel")
    """The minimum proficiency level of the range."""

    max_proficiency_level: Optional[float] = Field(default=UNSET, alias="MaxProficiencyLevel")
    """The maximum proficiency level of the range."""


class RangeDict(TypedDict):
    min_proficiency_level: NotRequired[float]
    max_proficiency_level: NotRequired[float]
