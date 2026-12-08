from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_evaluation_status import AutoEvaluationStatusOrStr


class AutoEvaluationDetails(SdkBaseModel):
    auto_evaluation_enabled: bool = Field(alias="AutoEvaluationEnabled")
    """Whether automated evaluation is enabled."""

    auto_evaluation_status: Optional[AutoEvaluationStatusOrStr] = Field(default=UNSET, alias="AutoEvaluationStatus")
    """The status of the contact auto-evaluation."""


class AutoEvaluationDetailsDict(TypedDict):
    auto_evaluation_enabled: bool
    auto_evaluation_status: NotRequired[AutoEvaluationStatusOrStr]
