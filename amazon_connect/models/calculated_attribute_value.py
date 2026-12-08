from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CalculatedAttributeValue(SdkBaseModel):
    calculated_attribute_name: Optional[str] = Field(default=UNSET, alias="CalculatedAttributeName")
    """The unique name of the calculated attribute."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the calculated attribute."""

    is_data_partial: Optional[str] = Field(default=UNSET, alias="IsDataPartial")
    """Indicates whether the calculated attribute's value is based on partial data. If the data is partial, it is set to
    true."""

    profile_id: Optional[str] = Field(default=UNSET, alias="ProfileId")
    """The profile id belonging to this calculated attribute value."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the calculated attribute."""

    last_object_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastObjectTimestamp")
    """The timestamp of the newest object included in the calculated attribute calculation."""


class CalculatedAttributeValueDict(TypedDict):
    calculated_attribute_name: NotRequired[str]
    display_name: NotRequired[str]
    is_data_partial: NotRequired[str]
    profile_id: NotRequired[str]
    value: NotRequired[str]
    last_object_timestamp: NotRequired[RFC3339DateTime]
