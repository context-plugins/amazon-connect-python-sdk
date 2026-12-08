from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoutingCriteriaInputStepExpiry(SdkBaseModel):
    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """The number of seconds that the contact will be routed only to agents matching this routing step, if expiry was
    configured for this routing step."""


class RoutingCriteriaInputStepExpiryDict(TypedDict):
    duration_in_seconds: NotRequired[int]
