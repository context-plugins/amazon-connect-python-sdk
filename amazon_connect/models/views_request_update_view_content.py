from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_view import StatusViewOrStr
from .view_input_content import ViewInputContent, ViewInputContentDict


class ViewsRequestUpdateViewContent(SdkBaseModel):
    status: StatusViewOrStr = Field(alias="Status")
    """Indicates the view status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content."""

    content: ViewInputContent = Field(alias="Content")


class ViewsRequestUpdateViewContentDict(TypedDict):
    status: StatusViewOrStr
    content: ViewInputContentDict
