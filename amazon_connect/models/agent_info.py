from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .device_info import DeviceInfo, DeviceInfoDict
from .enums.voice_enhancement_mode_amazon_connect_service_contacts_api import (
    VoiceEnhancementModeAmazonConnectServiceContactsApiOrStr,
)
from .hierarchy_groups import HierarchyGroups, HierarchyGroupsDict
from .participant_capabilities import ParticipantCapabilities, ParticipantCapabilitiesDict
from .state_transition import StateTransition, StateTransitionDict


class AgentInfo(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the agent who accepted the contact."""

    accepted_by_agent_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AcceptedByAgentTimestamp")
    """The timestamp when the contact was accepted by the agent."""

    preview_end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="PreviewEndTimestamp")
    """The timestamp when the agent finished previewing the contact."""

    connected_to_agent_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ConnectedToAgentTimestamp")
    """The timestamp when the contact was connected to the agent."""

    agent_pause_duration_in_seconds: Optional[int] = Field(default=UNSET, alias="AgentPauseDurationInSeconds")
    """Agent pause duration for a contact in seconds."""

    hierarchy_groups: Optional[HierarchyGroups] = Field(default=UNSET, alias="HierarchyGroups")
    device_info: Optional[DeviceInfo] = Field(default=UNSET, alias="DeviceInfo")
    capabilities: Optional[ParticipantCapabilities] = Field(default=UNSET, alias="Capabilities")
    after_contact_work_duration: Optional[int] = Field(default=UNSET, alias="AfterContactWorkDuration")
    """The difference in time, in whole seconds, between AfterContactWorkStartTimestamp and
    AfterContactWorkEndTimestamp."""

    after_contact_work_start_timestamp: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="AfterContactWorkStartTimestamp"
    )
    """The date and time when the agent started doing After Contact Work for the contact, in UTC time."""

    after_contact_work_end_timestamp: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="AfterContactWorkEndTimestamp"
    )
    """The date and time when the agent ended After Contact Work for the contact, in UTC time. In cases when agent
    finishes doing AfterContactWork for chat contacts and switches their activity status to offline or equivalent
    without clearing the contact in CCP, discrepancies may be noticed for AfterContactWorkEndTimestamp."""

    agent_initiated_hold_duration: Optional[int] = Field(default=UNSET, alias="AgentInitiatedHoldDuration")
    """The total hold duration in seconds initiated by the agent."""

    state_transitions: Optional[list[StateTransition]] = Field(default=UNSET, alias="StateTransitions")
    """List of StateTransition for a supervisor."""

    voice_enhancement_mode: Optional[VoiceEnhancementModeAmazonConnectServiceContactsApiOrStr] = Field(
        default=UNSET, alias="VoiceEnhancementMode"
    )
    """The voice enhancement mode used by the agent as the call is ending. Valid values: VOICE_ISOLATION |
    NOISE_SUPPRESSION | NONE. A value of null indicates this mode has not yet been set for this user."""

    active_region: Optional[str] = Field(default=UNSET, alias="ActiveRegion")
    """The Region where the agent was active when they handled the contact. For Amazon Connect Global Resiliency
    instances enabled for global routing, this indicates the Region in which the agent's session was established at the
    time of the contact."""


class AgentInfoDict(TypedDict):
    id: NotRequired[str]
    accepted_by_agent_timestamp: NotRequired[RFC3339DateTime]
    preview_end_timestamp: NotRequired[RFC3339DateTime]
    connected_to_agent_timestamp: NotRequired[RFC3339DateTime]
    agent_pause_duration_in_seconds: NotRequired[int]
    hierarchy_groups: NotRequired[HierarchyGroupsDict]
    device_info: NotRequired[DeviceInfoDict]
    capabilities: NotRequired[ParticipantCapabilitiesDict]
    after_contact_work_duration: NotRequired[int]
    after_contact_work_start_timestamp: NotRequired[RFC3339DateTime]
    after_contact_work_end_timestamp: NotRequired[RFC3339DateTime]
    agent_initiated_hold_duration: NotRequired[int]
    state_transitions: NotRequired[list[StateTransitionDict]]
    voice_enhancement_mode: NotRequired[VoiceEnhancementModeAmazonConnectServiceContactsApiOrStr]
    active_region: NotRequired[str]
