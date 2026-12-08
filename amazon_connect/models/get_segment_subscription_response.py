from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_subscriptions_api import StatusAmazonConnectServiceSubscriptionsApiOrStr
from .schedule_configuration import ScheduleConfiguration, ScheduleConfigurationDict
from .scheduled_executions import ScheduledExecutions, ScheduledExecutionsDict


class GetSegmentSubscriptionResponse(SdkBaseModel):
    status: Optional[StatusAmazonConnectServiceSubscriptionsApiOrStr] = Field(default=UNSET, alias="Status")
    """The current lifecycle status of the subscription. The following are valid values: STARTING: Initial snapshot is
    in progress. RUNNING: Notifications are active and running. STOPPED: Notifications have been stopped. FAILED:
    Notifications failed (for example, the Amazon Kinesis data stream became inaccessible)."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A status message providing additional context, such as a failure reason."""

    schedule_configuration: Optional[ScheduleConfiguration] = Field(default=UNSET, alias="ScheduleConfiguration")
    scheduled_executions: Optional[ScheduledExecutions] = Field(default=UNSET, alias="ScheduledExecutions")
    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartedAt")
    """The timestamp of when the subscription was first started."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of the most recent configuration change."""


class GetSegmentSubscriptionResponseDict(TypedDict):
    status: NotRequired[StatusAmazonConnectServiceSubscriptionsApiOrStr]
    message: NotRequired[str]
    schedule_configuration: NotRequired[ScheduleConfigurationDict]
    scheduled_executions: NotRequired[ScheduledExecutionsDict]
    started_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
