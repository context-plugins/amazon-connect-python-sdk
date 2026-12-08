from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspacesPagesRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the view to associate with the page."""

    page: str = Field(alias="Page")
    """The page identifier. Valid system pages include HOME and AGENT_EXPERIENCE. Custom pages cannot use the aws: or
    connect: prefixes."""

    slug: Optional[str] = Field(default=UNSET, alias="Slug")
    """The URL-friendly identifier for the page."""

    input_data: Optional[str] = Field(default=UNSET, alias="InputData")
    """A JSON string containing input parameters for the view, validated against the view's input schema."""


class WorkspacesPagesRequestDict(TypedDict):
    resource_arn: str
    page: str
    slug: NotRequired[str]
    input_data: NotRequired[str]
