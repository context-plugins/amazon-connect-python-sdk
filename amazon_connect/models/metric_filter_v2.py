from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricFilterV2(SdkBaseModel):
    metric_filter_key: Optional[str] = Field(default=UNSET, alias="MetricFilterKey")
    """The key to use for filtering data. Valid metric filter keys: ANSWERING_MACHINE_DETECTION_STATUS CASE_STATUS
    DISCONNECT_REASON FLOWS_ACTION_IDENTIFIER FLOWS_NEXT_ACTION_IDENTIFIER FLOWS_OUTCOME_TYPE FLOWS_RESOURCE_TYPE
    INITIATION_METHOD"""

    metric_filter_values: Optional[list[str]] = Field(default=UNSET, alias="MetricFilterValues")
    """The values to use for filtering data. Values for metric-level filters can be either a fixed set of values or a
    customized list, depending on the use case. For valid values of metric-level filters INITIATION_METHOD,
    DISCONNECT_REASON, and ANSWERING_MACHINE_DETECTION_STATUS, see ContactTraceRecord in the Connect Customer
    Administrator Guide. For valid values of the metric-level filter FLOWS_OUTCOME_TYPE, see the description for the
    Flow outcome metric in the Connect Customer Administrator Guide. For valid values of the metric-level filter
    BOT_CONVERSATION_OUTCOME_TYPE, see the description for th"""

    negate: Optional[bool] = Field(default=UNSET, alias="Negate")
    """If set to true, the API response contains results that filter out the results matched by the metric-level filters
    condition. By default, Negate is set to false."""


class MetricFilterV2Dict(TypedDict):
    metric_filter_key: NotRequired[str]
    metric_filter_values: NotRequired[list[str]]
    negate: NotRequired[bool]
