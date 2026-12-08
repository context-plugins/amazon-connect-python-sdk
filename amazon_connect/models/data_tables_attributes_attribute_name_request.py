from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.value_type_data_tables_attributes_attribute_name_request import (
    ValueTypeDataTablesAttributesAttributeNameRequestOrStr,
)
from .validation import Validation, ValidationDict


class DataTablesAttributesAttributeNameRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The new name for the attribute. Must conform to Connect human readable string specification and be unique within
    the data table."""

    value_type: ValueTypeDataTablesAttributesAttributeNameRequestOrStr = Field(alias="ValueType")
    """The updated value type for the attribute. When changing value types, existing values are not deleted but may
    return default values if incompatible."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The updated description for the attribute."""

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Whether the attribute should be treated as a primary key. Converting to primary attribute requires existing
    values to maintain uniqueness."""

    validation: Optional[Validation] = Field(default=UNSET, alias="Validation")


class DataTablesAttributesAttributeNameRequestDict(TypedDict):
    name: str
    value_type: ValueTypeDataTablesAttributesAttributeNameRequestOrStr
    description: NotRequired[str]
    primary: NotRequired[bool]
    validation: NotRequired[ValidationDict]
