from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .communication_limit import CommunicationLimit, CommunicationLimitDict


class CommunicationLimits(SdkBaseModel):
    """Exactly one member is set."""

    communication_limits_list: Optional[list[CommunicationLimit]] = Field(
        default=UNSET, alias="communicationLimitsList"
    )


class CommunicationLimitsDict(TypedDict):
    communication_limits_list: NotRequired[list[CommunicationLimitDict]]
