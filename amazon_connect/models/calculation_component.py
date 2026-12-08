from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_filter import MetricFilter, MetricFilterDict


class CalculationComponent(SdkBaseModel):
    alias: str = Field(alias="Alias")
    """The alias used to reference this component in the calculation expression."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of an AWS-managed metric used in this calculation component (for example, CONTACTS_HANDLED). Mutually
    exclusive with MetricId."""

    metric_id: Optional[str] = Field(default=UNSET, alias="MetricId")
    """The ARN of an AWS-managed metric used in this calculation component. Mutually exclusive with MetricName."""

    metric_filters: Optional[list[MetricFilter]] = Field(default=UNSET, alias="MetricFilters")
    """The filters applied to the calculation component."""


class CalculationComponentDict(TypedDict):
    alias: str
    metric_name: NotRequired[str]
    metric_id: NotRequired[str]
    metric_filters: NotRequired[list[MetricFilterDict]]
