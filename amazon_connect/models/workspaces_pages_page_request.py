from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkspacesPagesPageRequest(SdkBaseModel):
    new_page: Optional[str] = Field(default=UNSET, alias="NewPage")
    """The new page identifier, if changing the page name."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The Amazon Resource Name (ARN) of the view to associate with the page."""

    slug: Optional[str] = Field(default=UNSET, alias="Slug")
    """The URL-friendly identifier for the page."""

    input_data: Optional[str] = Field(default=UNSET, alias="InputData")
    """A JSON string containing input parameters for the view."""


class WorkspacesPagesPageRequestDict(TypedDict):
    new_page: NotRequired[str]
    resource_arn: NotRequired[str]
    slug: NotRequired[str]
    input_data: NotRequired[str]
