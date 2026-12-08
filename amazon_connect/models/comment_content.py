from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CommentContent(SdkBaseModel):
    body: str
    """Text in the body of a Comment on a case."""

    content_type: str = Field(alias="contentType")
    """Type of the text in the box of a Comment on a case."""


class CommentContentDict(TypedDict):
    body: str
    content_type: str
