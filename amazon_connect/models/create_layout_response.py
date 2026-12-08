from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateLayoutResponse(SdkBaseModel):
    layout_id: str = Field(alias="layoutId")
    """The unique identifier of the layout."""

    layout_arn: str = Field(alias="layoutArn")
    """The Amazon Resource Name (ARN) of the newly created layout."""


class CreateLayoutResponseDict(TypedDict):
    layout_id: str
    layout_arn: str
