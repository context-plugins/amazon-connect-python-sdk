from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_subscriptions_api import StatusAmazonConnectServiceSubscriptionsApiOrStr
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict


class PutSegmentSubscriptionResponse(SdkBaseModel):
    status: Optional[StatusAmazonConnectServiceSubscriptionsApiOrStr] = Field(default=UNSET, alias="Status")
    """The current lifecycle status of the subscription. The following are valid values: STARTING: Initial snapshot is
    in progress. RUNNING: Notifications are active and running. STOPPED: Notifications have been stopped. FAILED:
    Notifications failed (for example, the Amazon Kinesis data stream became inaccessible)."""

    schedule_configuration: Optional[ScheduleConfiguration] = Field(default=UNSET, alias="ScheduleConfiguration")
    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartedAt")
    """The timestamp of when the subscription was started."""


class PutSegmentSubscriptionResponseDict(TypedDict):
    status: NotRequired[StatusAmazonConnectServiceSubscriptionsApiOrStr]
    schedule_configuration: NotRequired[ScheduleConfigurationDict]
    started_at: NotRequired[RFC3339DateTime]
