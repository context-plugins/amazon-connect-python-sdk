from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .contact_metric_value import ContactMetricValue, ContactMetricValueDict
from .enums.name_contact_metric_result import NameContactMetricResultOrStr


class ContactMetricResult(SdkBaseModel):
    name: NameContactMetricResultOrStr = Field(alias="Name")
    """The name of the metric that was retrieved. This corresponds to the metric name specified in the request, such as
    POSITION_IN_QUEUE or ESTIMATED_WAIT_TIME."""

    value: ContactMetricValue = Field(alias="Value")
    """Exactly one member is set."""


class ContactMetricResultDict(TypedDict):
    name: NameContactMetricResultOrStr
    value: ContactMetricValueDict
