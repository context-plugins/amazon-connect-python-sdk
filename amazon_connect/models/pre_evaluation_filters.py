from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pre_evaluation_filter import PreEvaluationFilter, PreEvaluationFilterDict


class PreEvaluationFilters(SdkBaseModel):
    and_conditions: Optional[list[PreEvaluationFilter]] = Field(default=UNSET, alias="AndConditions")
    """A list of conditions that the rule evaluates together using AND logic. All conditions must be met for the event
    to be evaluated by the rule."""


class PreEvaluationFiltersDict(TypedDict):
    and_conditions: NotRequired[list[PreEvaluationFilterDict]]
