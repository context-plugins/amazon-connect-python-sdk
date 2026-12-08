from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_calculated_attribute_definition_item import (
    ListCalculatedAttributeDefinitionItem,
    ListCalculatedAttributeDefinitionItemDict,
)


class ListCalculatedAttributeDefinitionsResponse(SdkBaseModel):
    items: Optional[list[ListCalculatedAttributeDefinitionItem]] = Field(default=UNSET, alias="Items")
    """The list of calculated attribute definitions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous call to ListCalculatedAttributeDefinitions."""


class ListCalculatedAttributeDefinitionsResponseDict(TypedDict):
    items: NotRequired[list[ListCalculatedAttributeDefinitionItemDict]]
    next_token: NotRequired[str]
