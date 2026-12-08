from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartContactStreamingResponse(SdkBaseModel):
    streaming_id: str = Field(alias="StreamingId")
    """The identifier of the streaming configuration enabled."""


class StartContactStreamingResponseDict(TypedDict):
    streaming_id: str
