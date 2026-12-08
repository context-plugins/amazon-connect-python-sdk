from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_contact_metrics import ChatContactMetrics, ChatContactMetricsDict
from .participant_metrics import ParticipantMetrics, ParticipantMetricsDict


class ChatMetrics(SdkBaseModel):
    chat_contact_metrics: Optional[ChatContactMetrics] = Field(default=UNSET, alias="ChatContactMetrics")
    agent_metrics: Optional[ParticipantMetrics] = Field(default=UNSET, alias="AgentMetrics")
    customer_metrics: Optional[ParticipantMetrics] = Field(default=UNSET, alias="CustomerMetrics")


class ChatMetricsDict(TypedDict):
    chat_contact_metrics: NotRequired[ChatContactMetricsDict]
    agent_metrics: NotRequired[ParticipantMetricsDict]
    customer_metrics: NotRequired[ParticipantMetricsDict]
