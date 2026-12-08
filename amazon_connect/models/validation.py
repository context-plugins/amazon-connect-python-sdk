from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_enum import ValidationEnum, ValidationEnumDict


class Validation(SdkBaseModel):
    min_length: Optional[int] = Field(default=UNSET, alias="MinLength")
    """The minimum number of characters a text value can contain. Applies to TEXT value type and values within a
    TEXT_LIST. Must be less than or equal to MaxLength."""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """The maximum number of characters a text value can contain. Applies to TEXT value type and values within a
    TEXT_LIST. Must be greater than or equal to MinLength."""

    min_values: Optional[int] = Field(default=UNSET, alias="MinValues")
    """The minimum number of values in a list. Must be an integer greater than or equal to 0 and less than or equal to
    MaxValues. Applies to all list types."""

    max_values: Optional[int] = Field(default=UNSET, alias="MaxValues")
    """The maximum number of values in a list. Must be an integer greater than or equal to 0 and greater than or equal
    to MinValues. Applies to all list types."""

    ignore_case: Optional[bool] = Field(default=UNSET, alias="IgnoreCase")
    """Boolean that defaults to false. Applies to text lists and text primary attributes. When true, enforces
    case-insensitive uniqueness for primary attributes and allows case-insensitive lookups."""

    minimum: Optional[float] = Field(default=UNSET, alias="Minimum")
    """The smallest inclusive numeric value for NUMBER value type. Cannot be provided when ExclusiveMinimum is also
    provided. Must be less than or equal to Maximum and less than ExclusiveMaximum. Applies to NUMBER and values within
    NUMBER_LIST."""

    maximum: Optional[float] = Field(default=UNSET, alias="Maximum")
    """The largest inclusive numeric value for NUMBER value type. Can be provided alongside ExclusiveMaximum where both
    operate independently. Must be greater than or equal to Minimum and greater than ExclusiveMinimum. Applies to NUMBER
    and values within NUMBER_LIST."""

    exclusive_minimum: Optional[float] = Field(default=UNSET, alias="ExclusiveMinimum")
    """The smallest exclusive numeric value for NUMBER value type. Can be provided alongside Minimum where both operate
    independently. Must be less than ExclusiveMaximum and Maximum. Applies to NUMBER and values within NUMBER_LIST."""

    exclusive_maximum: Optional[float] = Field(default=UNSET, alias="ExclusiveMaximum")
    """The largest exclusive numeric value for NUMBER value type. Can be provided alongside Maximum where both operate
    independently. Must be greater than ExclusiveMinimum and Minimum. Applies to NUMBER and values within
    NUMBER_LIST."""

    multiple_of: Optional[float] = Field(default=UNSET, alias="MultipleOf")
    """Specifies that numeric values must be multiples of this number. Must be greater than 0. The result of dividing a
    value by this multiple must result in an integer. Applies to NUMBER and values within NUMBER_LIST."""

    enum: Optional[ValidationEnum] = Field(default=UNSET, alias="Enum")


class ValidationDict(TypedDict):
    min_length: NotRequired[int]
    max_length: NotRequired[int]
    min_values: NotRequired[int]
    max_values: NotRequired[int]
    ignore_case: NotRequired[bool]
    minimum: NotRequired[float]
    maximum: NotRequired[float]
    exclusive_minimum: NotRequired[float]
    exclusive_maximum: NotRequired[float]
    multiple_of: NotRequired[float]
    enum: NotRequired[ValidationEnumDict]
