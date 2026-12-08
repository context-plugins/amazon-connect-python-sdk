from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspacePage(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the view associated with this page."""

    page: Optional[str] = Field(default=UNSET, alias="Page")
    """The page identifier. System pages include HOME and AGENT_EXPERIENCE."""

    slug: Optional[str] = Field(default=UNSET, alias="Slug")
    """The URL-friendly identifier for the page."""

    input_data: Optional[str] = Field(default=UNSET, alias="InputData")
    """A JSON string containing input parameters passed to the view when the page is rendered."""


class WorkspacePageDict(TypedDict):
    resource_arn: NotRequired[str]
    page: NotRequired[str]
    slug: NotRequired[str]
    input_data: NotRequired[str]
