from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.agent_contact_state import AgentContactStateOrStr
from .enums.channel_amazon_connect_service_metrics_api import ChannelAmazonConnectServiceMetricsApiOrStr
from .enums.initiation_method_amazon_connect_service_metrics_api import (
    InitiationMethodAmazonConnectServiceMetricsApiOrStr,
)
from .queue_reference import QueueReference, QueueReferenceDict


class AgentContactReference(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    channel: Optional[ChannelAmazonConnectServiceMetricsApiOrStr] = Field(default=UNSET, alias="Channel")
    """The channel of the contact."""

    initiation_method: Optional[InitiationMethodAmazonConnectServiceMetricsApiOrStr] = Field(
        default=UNSET, alias="InitiationMethod"
    )
    """How the contact was initiated."""

    agent_contact_state: Optional[AgentContactStateOrStr] = Field(default=UNSET, alias="AgentContactState")
    """The state of the contact. When AgentContactState is set to CONNECTED_ONHOLD, StateStartTimestamp is not changed.
    Instead, StateStartTimestamp reflects the time the contact was CONNECTED to the agent."""

    state_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateStartTimestamp")
    """The epoch timestamp when the contact state started."""

    connected_to_agent_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ConnectedToAgentTimestamp")
    """The time at which the contact was connected to an agent."""

    queue: Optional[QueueReference] = Field(default=UNSET, alias="Queue")


class AgentContactReferenceDict(TypedDict):
    contact_id: NotRequired[str]
    channel: NotRequired[ChannelAmazonConnectServiceMetricsApiOrStr]
    initiation_method: NotRequired[InitiationMethodAmazonConnectServiceMetricsApiOrStr]
    agent_contact_state: NotRequired[AgentContactStateOrStr]
    state_start_timestamp: NotRequired[RFC3339DateTime]
    connected_to_agent_timestamp: NotRequired[RFC3339DateTime]
    queue: NotRequired[QueueReferenceDict]
