from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_view import StatusViewOrStr
from .view_input_content import ViewInputContent, ViewInputContentDict


class ViewsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique Id for each create view request to avoid duplicate view creation. For example, the view is idempotent
    ClientToken is provided."""

    status: StatusViewOrStr = Field(alias="Status")
    """Indicates the view status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content."""

    content: ViewInputContent = Field(alias="Content")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the view."""

    name: str = Field(alias="Name")
    """The name of the view."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the view resource (not specific to view version).These tags can be used to organize,
    track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }."""


class ViewsRequestDict(TypedDict):
    client_token: NotRequired[str]
    status: StatusViewOrStr
    content: ViewInputContentDict
    description: NotRequired[str]
    name: str
    tags: NotRequired[dict[str, str]]
