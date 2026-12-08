from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_details import AttributeDetails, AttributeDetailsDict
from .conditions import Conditions, ConditionsDict
from .enums.statistic import StatisticOrStr
from .filter import Filter, FilterDict


class DomainsCalculatedAttributesRequest(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the calculated attribute."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the calculated attribute."""

    attribute_details: AttributeDetails = Field(alias="AttributeDetails")
    conditions: Optional[Conditions] = Field(default=UNSET, alias="Conditions")
    filter: Optional[Filter] = Field(default=UNSET, alias="Filter")
    statistic: StatisticOrStr = Field(alias="Statistic")
    """The aggregation operation to perform for the calculated attribute."""

    use_historical_data: Optional[bool] = Field(default=UNSET, alias="UseHistoricalData")
    """Whether historical data ingested before the Calculated Attribute was created should be included in
    calculations."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsCalculatedAttributesRequestDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    attribute_details: AttributeDetailsDict
    conditions: NotRequired[ConditionsDict]
    filter: NotRequired[FilterDict]
    statistic: StatisticOrStr
    use_historical_data: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
