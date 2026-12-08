from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PostAcceptTimeoutConfig(SdkBaseModel):
    duration_in_seconds: int = Field(alias="DurationInSeconds")
    """Duration in seconds for the countdown timer after the agent accepted the contact."""


class PostAcceptTimeoutConfigDict(TypedDict):
    duration_in_seconds: int
