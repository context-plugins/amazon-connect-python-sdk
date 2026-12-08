from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value_type_amazon_connect_service_values_api import ValueTypeAmazonConnectServiceValuesApiOrStr
from .primary_value import PrimaryValue, PrimaryValueDict


class DataTableEvaluatedValue(SdkBaseModel):
    record_id: str = Field(alias="RecordId")
    """The value's record ID."""

    primary_values: list[PrimaryValue] = Field(alias="PrimaryValues")
    """The value's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The value's attribute name."""

    value_type: ValueTypeAmazonConnectServiceValuesApiOrStr = Field(alias="ValueType")
    """The value's value type."""

    found: bool = Field(alias="Found")
    """The value's found."""

    error: bool = Field(alias="Error")
    """The value's error."""

    evaluated_value: str = Field(alias="EvaluatedValue")
    """The value's evaluated value."""


class DataTableEvaluatedValueDict(TypedDict):
    record_id: str
    primary_values: list[PrimaryValueDict]
    attribute_name: str
    value_type: ValueTypeAmazonConnectServiceValuesApiOrStr
    found: bool
    error: bool
    evaluated_value: str
