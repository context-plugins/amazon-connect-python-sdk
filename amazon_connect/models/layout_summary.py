from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LayoutSummary(SdkBaseModel):
    layout_id: str = Field(alias="layoutId")
    """The unique identifier for of the layout."""

    layout_arn: str = Field(alias="layoutArn")
    """The Amazon Resource Name (ARN) of the layout."""

    name: str
    """The name of the layout."""


class LayoutSummaryDict(TypedDict):
    layout_id: str
    layout_arn: str
    name: str
