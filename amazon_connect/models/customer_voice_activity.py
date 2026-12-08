from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CustomerVoiceActivity(SdkBaseModel):
    greeting_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="GreetingStartTimestamp")
    """Timestamp that measures the beginning of the customer greeting from an outbound voice call."""

    greeting_end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="GreetingEndTimestamp")
    """Timestamp that measures the end of the customer greeting from an outbound voice call."""


class CustomerVoiceActivityDict(TypedDict):
    greeting_start_timestamp: NotRequired[RFC3339DateTime]
    greeting_end_timestamp: NotRequired[RFC3339DateTime]
