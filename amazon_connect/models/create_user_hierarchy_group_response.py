from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateUserHierarchyGroupResponse(SdkBaseModel):
    hierarchy_group_id: Optional[str] = Field(default=UNSET, alias="HierarchyGroupId")
    """The identifier of the hierarchy group."""

    hierarchy_group_arn: Optional[str] = Field(default=UNSET, alias="HierarchyGroupArn")
    """The Amazon Resource Name (ARN) of the hierarchy group."""


class CreateUserHierarchyGroupResponseDict(TypedDict):
    hierarchy_group_id: NotRequired[str]
    hierarchy_group_arn: NotRequired[str]
