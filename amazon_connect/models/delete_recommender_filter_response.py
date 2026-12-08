from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRecommenderFilterResponse(SdkBaseModel):
    message: str = Field(alias="Message")
    """A message that indicates the delete request is done."""


class DeleteRecommenderFilterResponseDict(TypedDict):
    message: str
