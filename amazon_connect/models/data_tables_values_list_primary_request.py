from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .primary_attribute_value_filter import PrimaryAttributeValueFilter, PrimaryAttributeValueFilterDict


class DataTablesValuesListPrimaryRequest(SdkBaseModel):
    record_ids: Optional[list[str]] = Field(default=UNSET, alias="RecordIds")
    """Optional list of specific record IDs to retrieve. Used for CloudFormation to effectively describe records by ID.
    If NextToken is provided, this parameter is ignored."""

    primary_attribute_values: Optional[list[PrimaryAttributeValueFilter]] = Field(
        default=UNSET, alias="PrimaryAttributeValues"
    )
    """Optional filter to retrieve primary values matching specific criteria."""


class DataTablesValuesListPrimaryRequestDict(TypedDict):
    record_ids: NotRequired[list[str]]
    primary_attribute_values: NotRequired[list[PrimaryAttributeValueFilterDict]]
