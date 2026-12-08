from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute_details import AttributeDetails, AttributeDetailsDict
from .conditions import Conditions, ConditionsDict
from .enums.statistic import StatisticOrStr
from .enums.status import StatusOrStr
from .filter import Filter, FilterDict
from .readiness import Readiness, ReadinessDict


class CreateCalculatedAttributeDefinitionResponse(SdkBaseModel):
    calculated_attribute_name: Optional[str] = Field(default=UNSET, alias="CalculatedAttributeName")
    """The unique name of the calculated attribute."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the calculated attribute."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the calculated attribute."""

    attribute_details: Optional[AttributeDetails] = Field(default=UNSET, alias="AttributeDetails")
    conditions: Optional[Conditions] = Field(default=UNSET, alias="Conditions")
    filter: Optional[Filter] = Field(default=UNSET, alias="Filter")
    statistic: Optional[StatisticOrStr] = Field(default=UNSET, alias="Statistic")
    """The aggregation operation to perform for the calculated attribute."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the calculated attribute definition was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the calculated attribute definition was most recently edited."""

    use_historical_data: Optional[bool] = Field(default=UNSET, alias="UseHistoricalData")
    """Whether historical data ingested before the Calculated Attribute was created should be included in
    calculations."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Status of the Calculated Attribute creation (whether all historical data has been indexed.)"""

    readiness: Optional[Readiness] = Field(default=UNSET, alias="Readiness")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class CreateCalculatedAttributeDefinitionResponseDict(TypedDict):
    calculated_attribute_name: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    attribute_details: NotRequired[AttributeDetailsDict]
    conditions: NotRequired[ConditionsDict]
    filter: NotRequired[FilterDict]
    statistic: NotRequired[StatisticOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    use_historical_data: NotRequired[bool]
    status: NotRequired[StatusOrStr]
    readiness: NotRequired[ReadinessDict]
    tags: NotRequired[dict[str, str]]
