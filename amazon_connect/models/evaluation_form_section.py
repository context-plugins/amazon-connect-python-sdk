from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_form_score_threshold import EvaluationFormScoreThreshold, EvaluationFormScoreThresholdDict

if TYPE_CHECKING:
    from .evaluation_form_item import EvaluationFormItem, EvaluationFormItemDict


class EvaluationFormSection(SdkBaseModel):
    title: str = Field(alias="Title")
    """The title of the section."""

    ref_id: str = Field(alias="RefId")
    """The identifier of the section. An identifier must be unique within the evaluation form."""

    instructions: Optional[str] = Field(default=UNSET, alias="Instructions")
    """The instructions of the section."""

    items: list[EvaluationFormItem] = Field(alias="Items")
    """The items of the section."""

    weight: Optional[float] = Field(default=UNSET, alias="Weight")
    """The scoring weight of the section."""

    is_excluded_from_scoring: Optional[bool] = Field(default=UNSET, alias="IsExcludedFromScoring")
    """The flag to exclude the section from scoring."""

    score_thresholds: Optional[list[EvaluationFormScoreThreshold]] = Field(default=UNSET, alias="ScoreThresholds")
    """The score thresholds for performance categories."""


class EvaluationFormSectionDict(TypedDict):
    title: str
    ref_id: str
    instructions: NotRequired[str]
    items: list[EvaluationFormItemDict]
    weight: NotRequired[float]
    is_excluded_from_scoring: NotRequired[bool]
    score_thresholds: NotRequired[list[EvaluationFormScoreThresholdDict]]
