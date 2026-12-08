from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_connect_service_metrics_api import TypeAmazonConnectServiceMetricsApiOrStr


class AvailableFilter(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the filter."""

    type_: Optional[TypeAmazonConnectServiceMetricsApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of the filter. Valid values: METRIC_LEVEL | RESOURCE_LEVEL."""


class AvailableFilterDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[TypeAmazonConnectServiceMetricsApiOrStr]
