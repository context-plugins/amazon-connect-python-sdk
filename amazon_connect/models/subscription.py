from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Subscription(SdkBaseModel):
    event: str = Field(alias="Event")
    """The name of the subscription."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the subscription."""


class SubscriptionDict(TypedDict):
    event: str
    description: NotRequired[str]
