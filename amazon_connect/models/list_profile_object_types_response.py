from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_profile_object_type_item import ListProfileObjectTypeItem, ListProfileObjectTypeItemDict


class ListProfileObjectTypesResponse(SdkBaseModel):
    items: Optional[list[ListProfileObjectTypeItem]] = Field(default=UNSET, alias="Items")
    """The list of ListProfileObjectTypes instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Identifies the next page of results to return."""


class ListProfileObjectTypesResponseDict(TypedDict):
    items: NotRequired[list[ListProfileObjectTypeItemDict]]
    next_token: NotRequired[str]
