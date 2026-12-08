from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataTablesAttributesRequestListDataTableAttributes(SdkBaseModel):
    attribute_ids: Optional[list[str]] = Field(default=UNSET, alias="AttributeIds")
    """Optional list of specific attribute IDs to retrieve. Used for CloudFormation to effectively describe attributes
    by ID. If NextToken is provided, this parameter is ignored."""


class DataTablesAttributesRequestListDataTableAttributesDict(TypedDict):
    attribute_ids: NotRequired[list[str]]
