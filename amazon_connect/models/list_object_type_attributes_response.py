from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_object_type_attribute_item import ListObjectTypeAttributeItem, ListObjectTypeAttributeItemDict


class ListObjectTypeAttributesResponse(SdkBaseModel):
    items: Optional[list[ListObjectTypeAttributeItem]] = Field(default=UNSET, alias="Items")
    """The items returned as part of the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous call."""


class ListObjectTypeAttributesResponseDict(TypedDict):
    items: NotRequired[list[ListObjectTypeAttributeItemDict]]
    next_token: NotRequired[str]
