from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimeoutConfig(SdkBaseModel):
    duration_in_seconds: int = Field(alias="durationInSeconds")


class TimeoutConfigDict(TypedDict):
    duration_in_seconds: int
