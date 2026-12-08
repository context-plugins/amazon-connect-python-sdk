from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QuestionOptionPointsConfiguration(SdkBaseModel):
    point_value: int = Field(alias="PointValue")
    """The point value assigned to the answer option."""

    is_bonus: Optional[bool] = Field(default=UNSET, alias="IsBonus")
    """The flag to mark the option as a bonus option."""


class QuestionOptionPointsConfigurationDict(TypedDict):
    point_value: int
    is_bonus: NotRequired[bool]
