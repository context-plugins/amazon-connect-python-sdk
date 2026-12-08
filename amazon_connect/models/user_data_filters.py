from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_filter import ContactFilter, ContactFilterDict


class UserDataFilters(SdkBaseModel):
    queues: Optional[list[str]] = Field(default=UNSET, alias="Queues")
    """A list of up to 100 queues or ARNs."""

    contact_filter: Optional[ContactFilter] = Field(default=UNSET, alias="ContactFilter")
    routing_profiles: Optional[list[str]] = Field(default=UNSET, alias="RoutingProfiles")
    """A list of up to 100 routing profile IDs or ARNs."""

    agents: Optional[list[str]] = Field(default=UNSET, alias="Agents")
    """A list of up to 100 agent IDs or ARNs."""

    user_hierarchy_groups: Optional[list[str]] = Field(default=UNSET, alias="UserHierarchyGroups")
    """A UserHierarchyGroup ID or ARN."""


class UserDataFiltersDict(TypedDict):
    queues: NotRequired[list[str]]
    contact_filter: NotRequired[ContactFilterDict]
    routing_profiles: NotRequired[list[str]]
    agents: NotRequired[list[str]]
    user_hierarchy_groups: NotRequired[list[str]]
