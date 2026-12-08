from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_attribute import DataTableAttribute, DataTableAttributeDict


class ListDataTableAttributesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    attributes: list[DataTableAttribute] = Field(alias="Attributes")
    """A list of data table attributes with their complete configuration and metadata."""


class ListDataTableAttributesResponseDict(TypedDict):
    next_token: NotRequired[str]
    attributes: list[DataTableAttributeDict]
