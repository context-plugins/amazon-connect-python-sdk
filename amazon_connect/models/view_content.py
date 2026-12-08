from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ViewContent(SdkBaseModel):
    input_schema: Optional[str] = Field(default=UNSET, alias="InputSchema")
    """The data schema matching data that the view template must be provided to render."""

    template: Optional[str] = Field(default=UNSET, alias="Template")
    """The view template representing the structure of the view."""

    actions: Optional[list[str]] = Field(default=UNSET, alias="Actions")
    """A list of possible actions from the view."""


class ViewContentDict(TypedDict):
    input_schema: NotRequired[str]
    template: NotRequired[str]
    actions: NotRequired[list[str]]
