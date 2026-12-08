from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchPutProfileObjectErrorItem(SdkBaseModel):
    id: str = Field(alias="Id")
    """The unique identifier of the item in the batch request that failed."""

    code: int = Field(alias="Code")
    """The HTTP status code for the error."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message describing the error."""


class BatchPutProfileObjectErrorItemDict(TypedDict):
    id: str
    code: int
    message: NotRequired[str]
