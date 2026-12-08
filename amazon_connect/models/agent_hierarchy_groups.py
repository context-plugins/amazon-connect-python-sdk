from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentHierarchyGroups(SdkBaseModel):
    l1_ids: Optional[list[str]] = Field(default=UNSET, alias="L1Ids")
    """The identifiers for level 1 hierarchy groups."""

    l2_ids: Optional[list[str]] = Field(default=UNSET, alias="L2Ids")
    """The identifiers for level 2 hierarchy groups."""

    l3_ids: Optional[list[str]] = Field(default=UNSET, alias="L3Ids")
    """The identifiers for level 3 hierarchy groups."""

    l4_ids: Optional[list[str]] = Field(default=UNSET, alias="L4Ids")
    """The identifiers for level 4 hierarchy groups."""

    l5_ids: Optional[list[str]] = Field(default=UNSET, alias="L5Ids")
    """The identifiers for level 5 hierarchy groups."""


class AgentHierarchyGroupsDict(TypedDict):
    l1_ids: NotRequired[list[str]]
    l2_ids: NotRequired[list[str]]
    l3_ids: NotRequired[list[str]]
    l4_ids: NotRequired[list[str]]
    l5_ids: NotRequired[list[str]]
