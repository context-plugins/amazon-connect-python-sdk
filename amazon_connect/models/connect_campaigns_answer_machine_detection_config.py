from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectCampaignsAnswerMachineDetectionConfig(SdkBaseModel):
    enable_answer_machine_detection: bool = Field(alias="enableAnswerMachineDetection")
    """Enable or disable answering machine detection"""

    await_answer_machine_prompt: Optional[bool] = Field(default=UNSET, alias="awaitAnswerMachinePrompt")
    """Enable or disable await answer machine prompt"""


class ConnectCampaignsAnswerMachineDetectionConfigDict(TypedDict):
    enable_answer_machine_detection: bool
    await_answer_machine_prompt: NotRequired[bool]
