from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TrafficDistributionGroupUserSummary(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The identifier for the user. This can be the ID or the ARN of the user."""


class TrafficDistributionGroupUserSummaryDict(TypedDict):
    user_id: NotRequired[str]
