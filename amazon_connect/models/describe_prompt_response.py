from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt import Prompt, PromptDict


class DescribePromptResponse(SdkBaseModel):
    prompt: Optional[Prompt] = Field(default=UNSET, alias="Prompt")


class DescribePromptResponseDict(TypedDict):
    prompt: NotRequired[PromptDict]
