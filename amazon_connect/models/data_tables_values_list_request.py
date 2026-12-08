from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .primary_attribute_value_filter import PrimaryAttributeValueFilter, PrimaryAttributeValueFilterDict


class DataTablesValuesListRequest(SdkBaseModel):
    record_ids: Optional[list[str]] = Field(default=UNSET, alias="RecordIds")
    """Optional list of specific record IDs to retrieve values for."""

    primary_attribute_values: Optional[list[PrimaryAttributeValueFilter]] = Field(
        default=UNSET, alias="PrimaryAttributeValues"
    )
    """Optional filter to retrieve values for records matching specific primary attribute criteria."""


class DataTablesValuesListRequestDict(TypedDict):
    record_ids: NotRequired[list[str]]
    primary_attribute_values: NotRequired[list[PrimaryAttributeValueFilterDict]]
