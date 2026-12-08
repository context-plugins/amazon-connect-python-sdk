from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_profile_objects_item import ListProfileObjectsItem, ListProfileObjectsItemDict


class ListProfileObjectsResponse(SdkBaseModel):
    items: Optional[list[ListProfileObjectsItem]] = Field(default=UNSET, alias="Items")
    """The list of ListProfileObject instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous call to ListProfileObjects."""


class ListProfileObjectsResponseDict(TypedDict):
    items: NotRequired[list[ListProfileObjectsItemDict]]
    next_token: NotRequired[str]
