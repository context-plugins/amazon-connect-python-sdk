from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.field_name import FieldNameOrStr
from .enums.order import OrderOrStr


class Sort(SdkBaseModel):
    field_name: FieldNameOrStr = Field(alias="FieldName")
    """The name of the field on which to sort."""

    order: OrderOrStr = Field(alias="Order")
    """An ascending or descending sort."""


class SortDict(TypedDict):
    field_name: FieldNameOrStr
    order: OrderOrStr
