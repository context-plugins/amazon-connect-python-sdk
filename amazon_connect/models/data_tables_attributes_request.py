from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.value_type_data_tables_attributes_request import ValueTypeDataTablesAttributesRequestOrStr
from .validation import Validation, ValidationDict


class DataTablesAttributesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name for the attribute. Must conform to Connect human readable string specification and have 1-127
    characters. Must not start with the reserved case insensitive values 'connect:' and 'aws:'. Whitespace trimmed
    before persisting. Must be unique for the data table using case-insensitive comparison."""

    value_type: ValueTypeDataTablesAttributesRequestOrStr = Field(alias="ValueType")
    """The type of value allowed or the resultant type after the value's expression is evaluated. Must be one of TEXT,
    TEXT_LIST, NUMBER, NUMBER_LIST, and BOOLEAN."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """An optional description for the attribute. Must conform to Connect human readable string specification and have
    0-250 characters. Whitespace trimmed before persisting."""

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Optional boolean that defaults to false. Determines if the value is used to identify a record in the table.
    Values for primary attributes must not be expressions."""

    validation: Optional[Validation] = Field(default=UNSET, alias="Validation")


class DataTablesAttributesRequestDict(TypedDict):
    name: str
    value_type: ValueTypeDataTablesAttributesRequestOrStr
    description: NotRequired[str]
    primary: NotRequired[bool]
    validation: NotRequired[ValidationDict]
