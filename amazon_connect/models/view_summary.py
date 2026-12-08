from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_view import StatusViewOrStr
from .enums.type_view_summary import TypeViewSummaryOrStr


class ViewSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the view."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the view."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the view."""

    type_: Optional[TypeViewSummaryOrStr] = Field(default=UNSET, alias="Type")
    """The type of the view."""

    status: Optional[StatusViewOrStr] = Field(default=UNSET, alias="Status")
    """Indicates the view status as either SAVED or PUBLISHED. The PUBLISHED status will initiate validation on the
    content."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the view."""


class ViewSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[TypeViewSummaryOrStr]
    status: NotRequired[StatusViewOrStr]
    description: NotRequired[str]
