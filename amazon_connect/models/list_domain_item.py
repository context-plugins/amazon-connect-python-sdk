from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListDomainItem(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The unique name of the domain."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the domain was created."""

    last_updated_at: RFC3339DateTime = Field(alias="LastUpdatedAt")
    """The timestamp of when the domain was most recently edited."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class ListDomainItemDict(TypedDict):
    domain_name: str
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    tags: NotRequired[dict[str, str]]
