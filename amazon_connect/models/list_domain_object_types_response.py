from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_object_types_list_item import DomainObjectTypesListItem, DomainObjectTypesListItemDict


class ListDomainObjectTypesResponse(SdkBaseModel):
    items: Optional[list[DomainObjectTypesListItem]] = Field(default=UNSET, alias="Items")
    """The list of domain object types."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous call to ListDomainObjectTypes."""


class ListDomainObjectTypesResponseDict(TypedDict):
    items: NotRequired[list[DomainObjectTypesListItemDict]]
    next_token: NotRequired[str]
