from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agent_hierarchy_groups import AgentHierarchyGroups, AgentHierarchyGroupsDict
from .ai_agents_criteria import AiAgentsCriteria, AiAgentsCriteriaDict
from .contact_analysis import ContactAnalysis, ContactAnalysisDict
from .control_plane_tag_filter import ControlPlaneTagFilter, ControlPlaneTagFilterDict
from .enums.channel_search_criteria import ChannelSearchCriteriaOrStr
from .enums.initiation_method_search_criteria import InitiationMethodSearchCriteriaOrStr
from .name_criteria import NameCriteria, NameCriteriaDict
from .search_contacts_additional_time_range import (
    SearchContactsAdditionalTimeRange,
    SearchContactsAdditionalTimeRangeDict,
)
from .searchable_contact_attributes import SearchableContactAttributes, SearchableContactAttributesDict
from .searchable_routing_criteria import SearchableRoutingCriteria, SearchableRoutingCriteriaDict
from .searchable_segment_attributes import SearchableSegmentAttributes, SearchableSegmentAttributesDict


class SearchCriteria(SdkBaseModel):
    name: Optional[NameCriteria] = Field(default=UNSET, alias="Name")
    agent_ids: Optional[list[str]] = Field(default=UNSET, alias="AgentIds")
    """The identifiers of agents who handled the contacts."""

    agent_hierarchy_groups: Optional[AgentHierarchyGroups] = Field(default=UNSET, alias="AgentHierarchyGroups")
    channels: Optional[list[ChannelSearchCriteriaOrStr]] = Field(default=UNSET, alias="Channels")
    """The list of channels associated with contacts."""

    contact_analysis: Optional[ContactAnalysis] = Field(default=UNSET, alias="ContactAnalysis")
    initiation_methods: Optional[list[InitiationMethodSearchCriteriaOrStr]] = Field(
        default=UNSET, alias="InitiationMethods"
    )
    """The list of initiation methods associated with contacts."""

    queue_ids: Optional[list[str]] = Field(default=UNSET, alias="QueueIds")
    """The list of queue IDs associated with contacts."""

    routing_criteria: Optional[SearchableRoutingCriteria] = Field(default=UNSET, alias="RoutingCriteria")
    additional_time_range: Optional[SearchContactsAdditionalTimeRange] = Field(
        default=UNSET, alias="AdditionalTimeRange"
    )
    searchable_contact_attributes: Optional[SearchableContactAttributes] = Field(
        default=UNSET, alias="SearchableContactAttributes"
    )
    searchable_segment_attributes: Optional[SearchableSegmentAttributes] = Field(
        default=UNSET, alias="SearchableSegmentAttributes"
    )
    active_regions: Optional[list[str]] = Field(default=UNSET, alias="ActiveRegions")
    """The list of active regions for contacts in ACGR instances."""

    contact_tags: Optional[ControlPlaneTagFilter] = Field(default=UNSET, alias="ContactTags")
    ai_agents: Optional[AiAgentsCriteria] = Field(default=UNSET, alias="AiAgents")


class SearchCriteriaDict(TypedDict):
    name: NotRequired[NameCriteriaDict]
    agent_ids: NotRequired[list[str]]
    agent_hierarchy_groups: NotRequired[AgentHierarchyGroupsDict]
    channels: NotRequired[list[ChannelSearchCriteriaOrStr]]
    contact_analysis: NotRequired[ContactAnalysisDict]
    initiation_methods: NotRequired[list[InitiationMethodSearchCriteriaOrStr]]
    queue_ids: NotRequired[list[str]]
    routing_criteria: NotRequired[SearchableRoutingCriteriaDict]
    additional_time_range: NotRequired[SearchContactsAdditionalTimeRangeDict]
    searchable_contact_attributes: NotRequired[SearchableContactAttributesDict]
    searchable_segment_attributes: NotRequired[SearchableSegmentAttributesDict]
    active_regions: NotRequired[list[str]]
    contact_tags: NotRequired[ControlPlaneTagFilterDict]
    ai_agents: NotRequired[AiAgentsCriteriaDict]
