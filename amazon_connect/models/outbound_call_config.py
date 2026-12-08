from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connect_campaigns_answer_machine_detection_config import (
    ConnectCampaignsAnswerMachineDetectionConfig,
    ConnectCampaignsAnswerMachineDetectionConfigDict,
)


class OutboundCallConfig(SdkBaseModel):
    connect_contact_flow_id: str = Field(alias="connectContactFlowId")
    connect_source_phone_number: Optional[str] = Field(default=UNSET, alias="connectSourcePhoneNumber")
    connect_queue_id: Optional[str] = Field(default=UNSET, alias="connectQueueId")
    answer_machine_detection_config: Optional[ConnectCampaignsAnswerMachineDetectionConfig] = Field(
        default=UNSET, alias="answerMachineDetectionConfig"
    )


class OutboundCallConfigDict(TypedDict):
    connect_contact_flow_id: str
    connect_source_phone_number: NotRequired[str]
    connect_queue_id: NotRequired[str]
    answer_machine_detection_config: NotRequired[ConnectCampaignsAnswerMachineDetectionConfigDict]
