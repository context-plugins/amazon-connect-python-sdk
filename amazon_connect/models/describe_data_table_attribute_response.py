from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_table_attribute import DataTableAttribute, DataTableAttributeDict


class DescribeDataTableAttributeResponse(SdkBaseModel):
    attribute: DataTableAttribute = Field(alias="Attribute")


class DescribeDataTableAttributeResponseDict(TypedDict):
    attribute: DataTableAttributeDict
