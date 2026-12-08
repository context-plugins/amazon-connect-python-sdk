from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DomainObjectTypesListItem(SdkBaseModel):
    object_type_name: str = Field(alias="ObjectTypeName")
    """The name that identifies the object type within the domain."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description explaining the purpose and characteristics of this object type."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the domain object type was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the domain object type was most recently edited."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainObjectTypesListItemDict(TypedDict):
    object_type_name: str
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
