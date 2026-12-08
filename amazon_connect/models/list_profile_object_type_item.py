from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListProfileObjectTypeItem(SdkBaseModel):
    object_type_name: str = Field(alias="ObjectTypeName")
    """The name of the profile object type."""

    description: str = Field(alias="Description")
    """Description of the profile object type."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the domain was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the profile object type was most recently edited."""

    max_profile_object_count: Optional[int] = Field(default=UNSET, alias="MaxProfileObjectCount")
    """The amount of profile object max count assigned to the object type."""

    max_available_profile_object_count: Optional[int] = Field(default=UNSET, alias="MaxAvailableProfileObjectCount")
    """The amount of provisioned profile object max count available."""

    source_priority: Optional[int] = Field(default=UNSET, alias="SourcePriority")
    """An integer that determines the priority of this object type when data from multiple sources is ingested. Lower
    values take priority. Object types without a specified source priority default to the lowest priority."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class ListProfileObjectTypeItemDict(TypedDict):
    object_type_name: str
    description: str
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    max_profile_object_count: NotRequired[int]
    max_available_profile_object_count: NotRequired[int]
    source_priority: NotRequired[int]
    tags: NotRequired[dict[str, str]]
