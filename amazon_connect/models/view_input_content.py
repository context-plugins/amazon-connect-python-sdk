from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ViewInputContent(SdkBaseModel):
    template: Optional[str] = Field(default=UNSET, alias="Template")
    """The view template representing the structure of the view."""

    actions: Optional[list[str]] = Field(default=UNSET, alias="Actions")
    """A list of possible actions from the view."""


class ViewInputContentDict(TypedDict):
    template: NotRequired[str]
    actions: NotRequired[list[str]]
