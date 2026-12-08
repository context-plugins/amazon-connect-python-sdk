from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_type import DataTypeOrStr
from .enums.order_amazon_connect_service_segment_definitions_api import (
    OrderAmazonConnectServiceSegmentDefinitionsApiOrStr,
)
from .enums.type_sort_attribute import TypeSortAttributeOrStr


class SortAttribute(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the attribute to sort by."""

    data_type: Optional[DataTypeOrStr] = Field(default=UNSET, alias="DataType")
    """The data type of the sort attribute (e.g., string, number, date)."""

    order: OrderAmazonConnectServiceSegmentDefinitionsApiOrStr = Field(alias="Order")
    """The sort order for the attribute (ascending or descending)."""

    type_: Optional[TypeSortAttributeOrStr] = Field(default=UNSET, alias="Type")
    """The type of attribute (e.g., profile, calculated)."""


class SortAttributeDict(TypedDict):
    name: str
    data_type: NotRequired[DataTypeOrStr]
    order: OrderAmazonConnectServiceSegmentDefinitionsApiOrStr
    type_: NotRequired[TypeSortAttributeOrStr]
