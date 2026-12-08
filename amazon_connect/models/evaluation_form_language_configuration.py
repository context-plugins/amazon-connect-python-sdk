from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.form_language import FormLanguageOrStr


class EvaluationFormLanguageConfiguration(SdkBaseModel):
    form_language: Optional[FormLanguageOrStr] = Field(default=UNSET, alias="FormLanguage")
    """The language for the evaluation form."""


class EvaluationFormLanguageConfigurationDict(TypedDict):
    form_language: NotRequired[FormLanguageOrStr]
