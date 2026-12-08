from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePromptResponse(SdkBaseModel):
    prompt_arn: Optional[str] = Field(default=UNSET, alias="PromptARN")
    """The Amazon Resource Name (ARN) of the prompt."""

    prompt_id: Optional[str] = Field(default=UNSET, alias="PromptId")
    """A unique identifier for the prompt."""


class CreatePromptResponseDict(TypedDict):
    prompt_arn: NotRequired[str]
    prompt_id: NotRequired[str]
