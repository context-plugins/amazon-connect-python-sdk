from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_filter_boolean_condition import MetricFilterBooleanCondition, MetricFilterBooleanConditionDict
from .metric_filter_number_condition import MetricFilterNumberCondition, MetricFilterNumberConditionDict
from .metric_filter_string_condition import MetricFilterStringCondition, MetricFilterStringConditionDict


class MetricFilter(SdkBaseModel):
    metric_filter_key: str = Field(alias="MetricFilterKey")
    """The key identifying the field to filter on."""

    negate: Optional[bool] = Field(default=UNSET, alias="Negate")
    """Specifies whether the filter condition is negated. When set to true, the filter excludes matching data instead of
    including it."""

    number_condition: Optional[MetricFilterNumberCondition] = Field(default=UNSET, alias="NumberCondition")
    string_condition: Optional[MetricFilterStringCondition] = Field(default=UNSET, alias="StringCondition")
    boolean_condition: Optional[MetricFilterBooleanCondition] = Field(default=UNSET, alias="BooleanCondition")


class MetricFilterDict(TypedDict):
    metric_filter_key: str
    negate: NotRequired[bool]
    number_condition: NotRequired[MetricFilterNumberConditionDict]
    string_condition: NotRequired[MetricFilterStringConditionDict]
    boolean_condition: NotRequired[MetricFilterBooleanConditionDict]
