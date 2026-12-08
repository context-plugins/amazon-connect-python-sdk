from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.source_type import SourceTypeOrStr


class EvaluationFormQuestionAutomationAnswerSource(SdkBaseModel):
    source_type: SourceTypeOrStr = Field(alias="SourceType")
    """The automation answer source type."""


class EvaluationFormQuestionAutomationAnswerSourceDict(TypedDict):
    source_type: SourceTypeOrStr
