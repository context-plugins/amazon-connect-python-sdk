from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Expiry(SdkBaseModel):
    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """The number of seconds to wait before expiring the routing step."""

    expiry_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpiryTimestamp")
    """The timestamp indicating when the routing step expires."""


class ExpiryDict(TypedDict):
    duration_in_seconds: NotRequired[int]
    expiry_timestamp: NotRequired[RFC3339DateTime]
