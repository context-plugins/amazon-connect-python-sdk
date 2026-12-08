from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extraction_definition_not_found_behavior import (
    ExtractionDefinitionNotFoundBehavior,
    ExtractionDefinitionNotFoundBehaviorDict,
)


class ExtractionConfiguration(SdkBaseModel):
    prompt_hint: str = Field(alias="PromptHint")
    """The prompt hint that guides the extraction. This text tells the generative AI model what data to look for in the
    customer interaction."""

    not_found_behavior: Optional[ExtractionDefinitionNotFoundBehavior] = Field(default=UNSET, alias="NotFoundBehavior")


class ExtractionConfigurationDict(TypedDict):
    prompt_hint: str
    not_found_behavior: NotRequired[ExtractionDefinitionNotFoundBehaviorDict]
