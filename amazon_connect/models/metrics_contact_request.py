from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .contact_metric_info import ContactMetricInfo, ContactMetricInfoDict


class MetricsContactRequest(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    metrics: list[ContactMetricInfo] = Field(alias="Metrics")
    """A list of contact level metrics to retrieve.Supported metrics include POSITION_IN_QUEUE (the contact's current
    position in the queue) and ESTIMATED_WAIT_TIME (the predicted time in seconds until the contact is connected to an
    agent)"""


class MetricsContactRequestDict(TypedDict):
    instance_id: str
    contact_id: str
    metrics: list[ContactMetricInfoDict]
