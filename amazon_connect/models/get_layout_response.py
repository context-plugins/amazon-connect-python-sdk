from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .layout_content import LayoutContent, LayoutContentDict


class GetLayoutResponse(SdkBaseModel):
    layout_id: str = Field(alias="layoutId")
    """The unique identifier of the layout."""

    layout_arn: str = Field(alias="layoutArn")
    """The Amazon Resource Name (ARN) of the newly created layout."""

    name: str
    """The name of the layout. It must be unique."""

    content: LayoutContent
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""

    deleted: Optional[bool] = UNSET
    """Denotes whether or not the resource has been deleted."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """Timestamp at which the resource was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """Timestamp at which the resource was created or last modified."""


class GetLayoutResponseDict(TypedDict):
    layout_id: str
    layout_arn: str
    name: str
    content: LayoutContentDict
    tags: NotRequired[dict[str, str]]
    deleted: NotRequired[bool]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
