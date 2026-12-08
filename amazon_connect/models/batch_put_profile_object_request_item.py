from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchPutProfileObjectRequestItem(SdkBaseModel):
    id: str = Field(alias="Id")
    """A unique identifier for this item in the batch request. Used to correlate items in the response."""

    object_: str = Field(alias="Object")
    """A string that is serialized from a JSON object."""


class BatchPutProfileObjectRequestItemDict(TypedDict):
    id: str
    object_: str
