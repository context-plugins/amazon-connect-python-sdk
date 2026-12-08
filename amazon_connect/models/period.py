from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit_amazon_connect_service_event_triggers_api import UnitAmazonConnectServiceEventTriggersApiOrStr


class Period(SdkBaseModel):
    unit: UnitAmazonConnectServiceEventTriggersApiOrStr = Field(alias="Unit")
    """The unit of time."""

    value: int = Field(alias="Value")
    """The amount of time of the specified unit."""

    max_invocations_per_profile: Optional[int] = Field(default=UNSET, alias="MaxInvocationsPerProfile")
    """The maximum allowed number of destination invocations per profile."""

    unlimited: Optional[bool] = Field(default=UNSET, alias="Unlimited")
    """If set to true, there is no limit on the number of destination invocations per profile. The default is false."""


class PeriodDict(TypedDict):
    unit: UnitAmazonConnectServiceEventTriggersApiOrStr
    value: int
    max_invocations_per_profile: NotRequired[int]
    unlimited: NotRequired[bool]
