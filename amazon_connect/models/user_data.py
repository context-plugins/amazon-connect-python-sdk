from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_contact_reference import AgentContactReference, AgentContactReferenceDict
from .agent_status_reference import AgentStatusReference, AgentStatusReferenceDict
from .hierarchy_path_reference import HierarchyPathReference, HierarchyPathReferenceDict
from .routing_profile_reference import RoutingProfileReference, RoutingProfileReferenceDict
from .user_reference import UserReference, UserReferenceDict


class UserData(SdkBaseModel):
    user: Optional[UserReference] = Field(default=UNSET, alias="User")
    routing_profile: Optional[RoutingProfileReference] = Field(default=UNSET, alias="RoutingProfile")
    hierarchy_path: Optional[HierarchyPathReference] = Field(default=UNSET, alias="HierarchyPath")
    status: Optional[AgentStatusReference] = Field(default=UNSET, alias="Status")
    available_slots_by_channel: Optional[dict[str, int]] = Field(default=UNSET, alias="AvailableSlotsByChannel")
    """A map of available slots by channel. The key is a channel name. The value is an integer: the available number of
    slots."""

    max_slots_by_channel: Optional[dict[str, int]] = Field(default=UNSET, alias="MaxSlotsByChannel")
    """A map of maximum slots by channel. The key is a channel name. The value is an integer: the maximum number of
    slots. This is calculated from MediaConcurrency of the RoutingProfile assigned to the agent."""

    active_slots_by_channel: Optional[dict[str, int]] = Field(default=UNSET, alias="ActiveSlotsByChannel")
    """A map of active slots by channel. The key is a channel name. The value is an integer: the number of active
    slots."""

    contacts: Optional[list[AgentContactReference]] = Field(default=UNSET, alias="Contacts")
    """A list of contact reference information."""

    next_status: Optional[str] = Field(default=UNSET, alias="NextStatus")
    """The Next status of the agent."""


class UserDataDict(TypedDict):
    user: NotRequired[UserReferenceDict]
    routing_profile: NotRequired[RoutingProfileReferenceDict]
    hierarchy_path: NotRequired[HierarchyPathReferenceDict]
    status: NotRequired[AgentStatusReferenceDict]
    available_slots_by_channel: NotRequired[dict[str, int]]
    max_slots_by_channel: NotRequired[dict[str, int]]
    active_slots_by_channel: NotRequired[dict[str, int]]
    contacts: NotRequired[list[AgentContactReferenceDict]]
    next_status: NotRequired[str]
