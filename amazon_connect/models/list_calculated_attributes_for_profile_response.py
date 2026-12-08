from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_calculated_attribute_for_profile_item import (
    ListCalculatedAttributeForProfileItem,
    ListCalculatedAttributeForProfileItemDict,
)


class ListCalculatedAttributesForProfileResponse(SdkBaseModel):
    items: Optional[list[ListCalculatedAttributeForProfileItem]] = Field(default=UNSET, alias="Items")
    """The list of calculated attributes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous call to ListCalculatedAttributesForProfile."""


class ListCalculatedAttributesForProfileResponseDict(TypedDict):
    items: NotRequired[list[ListCalculatedAttributeForProfileItemDict]]
    next_token: NotRequired[str]
