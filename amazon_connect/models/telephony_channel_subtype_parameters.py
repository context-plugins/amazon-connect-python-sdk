from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_campaigns_answer_machine_detection_config import (
    ConnectCampaignsAnswerMachineDetectionConfig,
    ConnectCampaignsAnswerMachineDetectionConfigDict,
)


class TelephonyChannelSubtypeParameters(SdkBaseModel):
    destination_phone_number: str = Field(alias="destinationPhoneNumber")
    attributes: dict[str, str]
    connect_source_phone_number: Optional[str] = Field(default=UNSET, alias="connectSourcePhoneNumber")
    answer_machine_detection_config: Optional[ConnectCampaignsAnswerMachineDetectionConfig] = Field(
        default=UNSET, alias="answerMachineDetectionConfig"
    )
    ring_timeout: Optional[int] = Field(default=UNSET, alias="ringTimeout")


class TelephonyChannelSubtypeParametersDict(TypedDict):
    destination_phone_number: str
    attributes: dict[str, str]
    connect_source_phone_number: NotRequired[str]
    answer_machine_detection_config: NotRequired[ConnectCampaignsAnswerMachineDetectionConfigDict]
    ring_timeout: NotRequired[int]
