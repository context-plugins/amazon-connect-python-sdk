from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_campaigns_answer_machine_detection_config import (
    ConnectCampaignsAnswerMachineDetectionConfig,
    ConnectCampaignsAnswerMachineDetectionConfigDict,
)


class TelephonyOutboundConfig(SdkBaseModel):
    connect_contact_flow_id: str = Field(alias="connectContactFlowId")
    connect_source_phone_number: Optional[str] = Field(default=UNSET, alias="connectSourcePhoneNumber")
    answer_machine_detection_config: Optional[ConnectCampaignsAnswerMachineDetectionConfig] = Field(
        default=UNSET, alias="answerMachineDetectionConfig"
    )
    ring_timeout: Optional[int] = Field(default=UNSET, alias="ringTimeout")


class TelephonyOutboundConfigDict(TypedDict):
    connect_contact_flow_id: str
    connect_source_phone_number: NotRequired[str]
    answer_machine_detection_config: NotRequired[ConnectCampaignsAnswerMachineDetectionConfigDict]
    ring_timeout: NotRequired[int]
