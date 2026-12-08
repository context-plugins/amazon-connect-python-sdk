from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QuestionPointsConfiguration(SdkBaseModel):
    max_point_value: Optional[int] = Field(default=UNSET, alias="MaxPointValue")
    """The maximum point value."""

    min_point_value: Optional[int] = Field(default=UNSET, alias="MinPointValue")
    """The minimum point value."""

    is_bonus: Optional[bool] = Field(default=UNSET, alias="IsBonus")
    """The flag to mark the question as a bonus question."""


class QuestionPointsConfigurationDict(TypedDict):
    max_point_value: NotRequired[int]
    min_point_value: NotRequired[int]
    is_bonus: NotRequired[bool]
