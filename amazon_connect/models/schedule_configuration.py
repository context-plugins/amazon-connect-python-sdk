from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit_amazon_connect_service_subscriptions_api import UnitAmazonConnectServiceSubscriptionsApiOrStr


class ScheduleConfiguration(SdkBaseModel):
    interval: int = Field(alias="Interval")
    """The interval between scheduled executions."""

    unit: Optional[UnitAmazonConnectServiceSubscriptionsApiOrStr] = Field(default=UNSET, alias="Unit")
    """The unit for the interval. The following are valid values: HOURLY: The interval is measured in hours."""


class ScheduleConfigurationDict(TypedDict):
    interval: int
    unit: NotRequired[UnitAmazonConnectServiceSubscriptionsApiOrStr]
