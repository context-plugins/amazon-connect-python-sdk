from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnswerMachineDetectionConfig(SdkBaseModel):
    enable_answer_machine_detection: Optional[bool] = Field(default=UNSET, alias="EnableAnswerMachineDetection")
    """The flag to indicate if answer machine detection analysis needs to be performed for a voice call. If set to true,
    TrafficType must be set as CAMPAIGN."""

    await_answer_machine_prompt: Optional[bool] = Field(default=UNSET, alias="AwaitAnswerMachinePrompt")
    """Wait for the answering machine prompt."""


class AnswerMachineDetectionConfigDict(TypedDict):
    enable_answer_machine_detection: NotRequired[bool]
    await_answer_machine_prompt: NotRequired[bool]
