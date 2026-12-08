from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_object_type_attribute_values_item import (
    ListObjectTypeAttributeValuesItem,
    ListObjectTypeAttributeValuesItemDict,
)


class ListObjectTypeAttributeValuesResponse(SdkBaseModel):
    items: Optional[list[ListObjectTypeAttributeValuesItem]] = Field(default=UNSET, alias="Items")
    """A list of unique attribute values sorted on the basis of LastUpdatedAt."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous call to call ListObjectTypeAttributeValues."""


class ListObjectTypeAttributeValuesResponseDict(TypedDict):
    items: NotRequired[list[ListObjectTypeAttributeValuesItemDict]]
    next_token: NotRequired[str]
