from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hierarchy_group_match_type import HierarchyGroupMatchTypeOrStr


class HierarchyGroupCondition(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value in the hierarchy group condition."""

    hierarchy_group_match_type: Optional[HierarchyGroupMatchTypeOrStr] = Field(
        default=UNSET, alias="HierarchyGroupMatchType"
    )
    """The type of hierarchy group match."""


class HierarchyGroupConditionDict(TypedDict):
    value: NotRequired[str]
    hierarchy_group_match_type: NotRequired[HierarchyGroupMatchTypeOrStr]
