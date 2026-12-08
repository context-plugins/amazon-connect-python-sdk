from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class ListCalculatedAttributeDefinitionItem(SdkBaseModel):
    calculated_attribute_name: Optional[str] = Field(default=UNSET, alias="CalculatedAttributeName")
    """The unique name of the calculated attribute."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the calculated attribute."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The threshold for the calculated attribute."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The threshold for the calculated attribute."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the calculated attribute definition was most recently edited."""

    use_historical_data: Optional[bool] = Field(default=UNSET, alias="UseHistoricalData")
    """Whether historical data ingested before the Calculated Attribute was created should be included in
    calculations."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Status of the Calculated Attribute creation (whether all historical data has been indexed.)"""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class ListCalculatedAttributeDefinitionItemDict(TypedDict):
    calculated_attribute_name: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    use_historical_data: NotRequired[bool]
    status: NotRequired[StatusOrStr]
    tags: NotRequired[dict[str, str]]
