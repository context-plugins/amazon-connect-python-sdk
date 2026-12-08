from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ContactScheduleRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact."""

    scheduled_time: RFC3339DateTime = Field(alias="ScheduledTime")
    """The timestamp, in Unix Epoch seconds format, at which to start running the inbound flow. The scheduled time
    cannot be in the past. It must be within up to 6 days in future."""


class ContactScheduleRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    scheduled_time: RFC3339DateTime
